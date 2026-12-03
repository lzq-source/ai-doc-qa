# 基于 RAG 的个人知识库问答系统（ai-doc-qa）

一个基于本地大模型的文档问答 Web 应用：上传 txt/pdf/md 文档，用自然语言提问，系统先从向量库中检索与问题相关的文档片段、再据此回答，并标注答案来源；文档里没有的内容会老实说"资料里没有"，不瞎编。对话历史存入 MySQL，支持流式输出，整个应用可用 Docker 一键启动。

## 在线演示

- 暂未部署公网地址（待上线后补充）。
- 本地运行后访问前端：http://localhost:8501 ，接口文档：http://localhost:8000/docs

## 系统架构

```mermaid
flowchart LR
    A[文档 txt/pdf/md] --> B[文本切块]
    B --> C[Embedding 向量化]
    C --> D[(ChromaDB 向量库)]
    E[用户问题] --> F[问题向量化]
    F --> G[相似度检索 top_k]
    D --> G
    G --> H[拼入提示词]
    H --> I[Ollama Qwen2.5]
    I --> J[答案+来源]
    J --> K[FastAPI 后端]
    K --> L[Streamlit 前端]
    K --> M[(MySQL 对话历史)]
```

## 技术栈

- 大模型：Ollama + Qwen2.5:3b（本地部署，数据不出本机）
- Embedding：Ollama + nomic-embed-text（768 维）
- 向量库：ChromaDB
- 后端：FastAPI + Uvicorn
- 前端：Streamlit
- 数据库：MySQL（存对话历史）
- 文档解析：pdfplumber
- 部署：Docker

## 核心功能

- 文档上传与解析（txt/pdf/md），上传后自动重建知识库
- 文本切块、向量化入库
- 相似度检索（top_k=5，支持跨文档召回）
- 基于检索内容问答，带来源标注，无依据时拒答
- 流式输出（打字机效果），对话历史落 MySQL、重启不丢

## 项目结构（主线文件）

| 文件 | 作用 |
| --- | --- |
| `api.py` | FastAPI 后端入口：`/ask`、`/ask_stream`、`/upload` 路由，启动时建表 |
| `web.py` | Streamlit 前端：上传文档、流式对话界面 |
| `rag_bot.py` | RAG 核心：检索 + 拼提示词 + 调模型，含普通与流式两种问答 |
| `vector_store.py` | 向量库封装：ChromaDB 的增、查、清空 |
| `embedding.py` | 调用 nomic-embed-text 把文本转向量 |
| `loader.py` | 文档加载：按扩展名读取 txt/pdf/md |
| `splitter.py` | 文本切块（chunk_size + overlap） |
| `ollama_client.py` | Ollama 客户端封装：地址走 `OLLAMA_BASE_URL` 环境变量 |
| `db.py` | MySQL 操作：建表、保存问答记录，地址走环境变量 |
| `test_latency.py` | 延迟压测脚本：20 个不重复问题跑完整流，统计首 token 延迟 |
| `check_db.py` | MySQL 落库记录检查工具（排查流式接口问题时用） |
| `Dockerfile` | 镜像构建脚本（离线版） |
| `requirements.txt` | 依赖清单（固定版本） |
| `eval/` | 30 题抽检题库、三轮逐题回归记录、延迟实测原始数据与脚本 |

## 快速开始

### 本地运行

1. 安装 Ollama 后，拉取对话模型和嵌入模型：
```
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
```

2. 创建并激活虚拟环境，安装依赖：
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

3. 启动后端（端口 8000）：
```
python -m uvicorn api:app --reload
```

4. 另开一个终端，启动前端（端口 8501）：
```
python -m streamlit run web.py
```

5. 浏览器打开 http://localhost:8501 即可使用。

### Docker 一键启动

本仓库 Dockerfile 为**离线版**，构建前需要先在主机准备好 Linux 版依赖 wheels（wheels 不提交进 git）：
```
python -m pip download -r requirements.txt -d wheels --only-binary=:all: --platform manylinux2014_x86_64 --platform manylinux_2_28_x86_64 --python-version 312 --implementation cp -i https://pypi.tuna.tsinghua.edu.cn/simple
python -m pip download uvloop -d wheels --only-binary=:all: --platform manylinux2014_x86_64 --platform manylinux_2_28_x86_64 --python-version 312 --implementation cp -i https://pypi.tuna.tsinghua.edu.cn/simple
```

然后构建并运行：
```
docker build -t ai-doc-qa .
docker run --name doc-qa -p 8000:8000 -e DB_HOST=host.docker.internal -e OLLAMA_HOST=http://host.docker.internal:11434 ai-doc-qa
```

容器通过 `host.docker.internal` 连接宿主机上的 MySQL 和 Ollama，运行前请确保这两个服务已启动、且 Ollama 已设置允许外部访问（`OLLAMA_HOST=0.0.0.0`）。

## 项目亮点与踩坑

- **离线 Docker 架构**：本机 WSL/容器虚拟网络又慢又容易损坏大文件（实测容器内 pip 约 41 kB/s、大文件哈希校验失败），改为在主机用快网络下好 wheels、COPY 进容器本地安装，依赖安装从约 24 分钟降到约 23 秒，且构建全程不联网、可复现。
- **环境变量配置**：数据库和 Ollama 地址用 `os.getenv` 读取，同一份代码在本机（默认 localhost）和容器（运行时传入）都能跑，不用维护两套代码。
- **检索与来源**：每次启动从 docs 重新扫描、重建向量库（先 clear 再写入），不依赖持久化数据；答案附去重后的来源文件，可溯源。
- **流式输出**：`/ask_stream` 边生成边返回、同时把完整答案攒起来落库，兼顾打字机体验和历史记录。

## 评测与回归

30 题抽检题库（库内 25 + 库外 5），三轮全测，判分标准前置：

- 题库与判分要点：[`eval/RAG抽检_出题清单_30题.md`](eval/RAG抽检_出题清单_30题.md)
- 三轮逐题记录：[`eval/RAG三轮回归_逐题记录_重判.md`](eval/RAG三轮回归_逐题记录_重判.md)
- 汇总：库内答对 18 / 18 / 19（分母 25 / 23 / 25），误拒 5 / 2 / 4，该拒未拒 0；库外 5 题三轮均正确拒答。
- 稳定错例：Q14「油温几成热」三轮全误拒；系统性问题：Q23「Embedding 模型」第 2、3 轮答成 Ollama。

延迟实测（2026-12-03，20 个不重复问题，qwen2.5:3b，本机 CPU）：首 token 中位数 **8.8s**、P95 **14.3s**；20 条原始值见 [`eval/延迟实测_2026-12-03_20次.txt`](eval/延迟实测_2026-12-03_20次.txt)，测量脚本见 [`eval/measure_latency_direct.py`](eval/measure_latency_direct.py)。

## 效果截图

![Web 版问答效果](images/qa-demo.png)
