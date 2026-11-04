import streamlit as st
import requests as req

st.title("AI 文档问答")

# 一、上传文件
uploaded = st.file_uploader("上传文档(txt/pdf)",type=["txt","pdf"])
if uploaded is not None:
    files = {"file":(uploaded.name,uploaded.getvalue())}
    req.post("http://127.0.0.1:8000/upload",files=files)
    st.success("文档已上传")

# 二、初始化聊天记录(session_state 里没有就建一个空列表)
if "history" not in st.session_state:
    st.session_state.history = []
 

# 显示历史消息
for msg in st.session_state.history:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# 三、输入框：输入问题、发请求、显示答案
question = st.chat_input("请输入问题")
if question:
    # 1. 先把用户的问题存进历史
    st.session_state.history.append({"role":"user","content":question})
    # 2. 发给后端 /ask (问答用 json=)
    resp = req.post("http://127.0.0.1:8000/ask",json={"question":question})

    answer = resp.json()["answer"]
    # 3. 把答案存进历史
    st.session_state.history.append({"role":"assistant","content":answer})
    # 4. 重新运行，让界面刷新、显示新消息
    st.rerun()


