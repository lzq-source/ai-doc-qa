import os
import ollama

# 客户端连接地址：读自定义变量 OLLAMA_BASE_URL，默认本机。
# 不用官方的 OLLAMA_HOST 原因：它被服务端（监听地址）和客户端（连接地址）共用，
# 为 Docker 设成 0.0.0.0 后，本机客户端会去连 0.0.0.0，导致 502。
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

client = ollama.Client(host=OLLAMA_BASE_URL)
