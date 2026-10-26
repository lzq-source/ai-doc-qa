# AI文档问答(ai-doc-qa)

一个基于本地大模型的命令行文档问答工具：给它一份或者多份文档(txt/pdf)，他只基于文档内容回答，文档里面没有的会老实说“资料里没有”，不会瞎编。

## 功能

- 支持 txt 和 PDF 文档
- 支持多个文档合并问答
- 多轮追问，能记住上下文
- 本地运行，数据不出本机，隐私安全

## 技术栈

- Python 3
- Ollama + Qwen2.5(本地大模型)
- pdfplumber (PDF解析)

## 如何运行

1.安装并启动 Ollama，下载模型：

```

ollama pull qwen2.5:3b
```

2.激活虚拟环境：

```

venv\Scripts\activate
```
3.单个文档

```

python doc_qa.py docs/test.pdf
```
4.多个文档

```

python doc_qa.py docs/test.pdf docs/note.txt
```

5.输入问题开始对话，输入`quit`退出。

## 项目结构

| 文件 | 作用 |
|---|---|
| `doc_qa.py` | 主程序入口：参数检查、读取文档、启动问答循环 |
| `loader.py` | `DocumentLoader` 类：根据扩展名读取 txt/pdf |
| `bot.py` | `DocQABot` 类：管理对话历史、调用模型 |
| `chat.py` | 最简单的多轮循环对话脚本（入门练习） |
| `docs/` | 测试文档目录（test.pdf、note.txt） |
| `test.txt` | 张三旅行资料（文本测试用例）|
| `empty.txt` | 空文件测试用例 |
| `_make_pdf.py` | 生成测试 PDF 的工具脚本 |

## 效果截图

![多文档问答效果](images/qa-demo.png)