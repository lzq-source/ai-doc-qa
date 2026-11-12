# 基础镜像：精简版 Python 3.12
FROM python:3.12-slim

# 容器内的工作目录
WORKDIR /app

# 先复制依赖清单和离线 wheels（这两样不变，下面的安装层就能缓存）
COPY requirements.txt .
COPY wheels ./wheels

# 离线安装：只从本地 wheels 找包，完全不联网
RUN pip install --no-index --find-links=./wheels -r requirements.txt

# 再复制项目代码（改代码时只有这层变，依赖不用重装）
COPY . .

# 容器启动命令，0.0.0.0 允许外部访问
CMD ["python","-m","uvicorn","api:app","--host","0.0.0.0","--port","8000"]
