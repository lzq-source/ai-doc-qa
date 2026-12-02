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
    # 2. 发到流式端点，request 加stream=True
    resp = req.post("http://127.0.0.1:8000/ask_stream",json={"question":question},stream=True)

    # 状态码不对就先报错，别往下走
    if resp.status_code != 200:
        with st.chat_message("assistant"):
            st.error(f"后端返回错误：{resp.status_code}")
        st.stop()

    # 3.生成器：把收到的bytes逐块解码成文字
    def read_stream():
        for chunk in resp.iter_content(chunk_size=None):
            if chunk:
                yield chunk.decode("utf-8")

    # 4.在助手气泡里逐块显示，write_stream 返回完整文本
    with st.chat_message("assistant"):
        answer = st.write_stream(read_stream())
        # 兜底：流为空时给提示，避免空气泡这种静默失败
        if not answer or not str(answer).strip():
            answer = "（系统没有返回内容，请重试）"
            st.warning(answer)

    # 5.把完整答案存进历史，再刷新
    st.session_state.history.append({"role":"assistant","content":answer})
    st.rerun()

