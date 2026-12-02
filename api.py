import os
from fastapi import FastAPI
from pydantic import BaseModel 
from rag_bot import RAGBot
from fastapi import UploadFile,File
from fastapi.responses import StreamingResponse
import db
# UploadFile 是FastAPI专门用于处理上传文件类型，它封装了文件元数据(如文件名、内容类型) 和异步读取方法
# File是一个依赖项，用于告诉FastAPI该参数应该从请求的multipart/form-data(带文件的表单) 表单中获取文件数据

db.init_db()

app = FastAPI(title="AI 文档问答 API")

# 扫描函数，把启动的bot改成动态加载
def list_docs():
    """扫描 docs 目录,返回所有txt/pdf/md 的路径"""
    paths = []
    for name in os.listdir("docs"):
        if name.endswith(".txt") or name.endswith(".pdf") or name.endswith('.md'):
            paths.append(f"docs/{name}")
    return paths

bot = RAGBot(list_docs(),top_k=5)

# 定义请求体的格式(Pydantic 会自动校验)
class QuestionRequest(BaseModel):
    question:str

# 装饰器，注册一个get请求接口
@app.get("/")
def home():
    return {"message":"AI 文档问答服务已启动"}

# 装饰器，注册一个接收json数据的接口
@app.post("/ask")
def ask(req:QuestionRequest):
    answer = bot.ask(req.question)
    db.save_record(req.question,answer)
    # 这里后面接你的 RAG 逻辑
    return {"question":req.question,"answer":answer}

@app.post("/ask_stream")
def ask_stream(req:QuestionRequest):
    # 生成器：把 RAGBot 吐的每一块。再往外吐
    def generate():
        full_answer = []        # 准备一个列表，把每一块攒起来
        try:
            for piece in bot.ask_stream(req.question):
                full_answer.append(piece)
                yield piece        # 一边照常往外吐，打字机效果不受影响
            # 流完把攒好的完整答案拼接起来，存一条
            db.save_record(req.question,"".join(full_answer))
        except Exception as e:
            # 流式响应一旦开始，状态码已经发出无法改，只能把错误作为内容吐给前端
            yield f"\n（生成出错：{e}，请重试）"
        # 用StreamingResponse 包装，media_type 告诉浏览器这是纯文本
    return StreamingResponse(generate(),media_type="text/plain")

# 装饰器，注册一个post请求路由/upload。客户端需要向这个地址发送post请求并携带文件。
@app.post("/upload")

# 定义了一个异步函数，允许在内部使用await关键字(比如等待文件读取完成时不阻塞服务器)。
# file:UploadFile :参数类型注解，表示file是一个UploadFile对象
# = File(...):FastAPI的依赖注入语法。File(...)表示该参数是从请求文件字段中获取的，
# ...表示该参数是必需的，客户端必须上传这个文件
async def upload(file:UploadFile = File(...)):
    global bot
    # 把上传的文件保存到 docs 目录
    save_path = f"docs/{file.filename}"
    with open(save_path,'wb') as f:
      f.write(await file.read())
    # 重新扫描 docs、重新建知识库
    bot = RAGBot(list_docs(),top_k=5)
    return {"message":f"已收到文件；{file.filename}","path":save_path}