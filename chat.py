"""
第一个 AI 对话脚本：调用本地 Ollama，在命令行里和大模型多轮对话。
前置：Ollama 已安装、服务已启动、已下载 qwen2.5:3b。
运行：venv\\Scripts\\python.exe chat.py
"""

import ollama

# messages 保存完整对话历史，模型靠它“记住”上下文
messages = [
    {"role": "system", "content": "你是一个乐于助人的中文助手，回答尽量简洁。"}
]

print("AI 已就绪，输入 quit 退出。")
while True:
    user_input = input("你: ")
    if user_input.strip().lower() == "quit":
        break

    # 把本轮用户的话加入历史
    messages.append({"role": "user", "content": user_input})

    # 调用本地模型，把全部历史发过去
    response = ollama.chat(model="qwen2.5:3b", messages=messages)
    answer = response["message"]["content"]

    print("AI:", answer)
    # 把模型的回答也加入历史，下一轮才能接上
    messages.append({"role": "assistant", "content": answer})
