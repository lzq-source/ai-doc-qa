from fastapi import FastAPI
from pydantic import BaseModel 
from rag_bot import RAGBot
from fastapi import UploadFile,File
# UploadFile 是FastAPI专门用于处理上传文件类型，它封装了文件元数据(如文件名、内容类型) 和异步读取方法
# File是一个依赖项，用于告诉FastAPI该参数应该从请求的multipart/form-data(带文件的表单) 表单中获取文件数据


app = FastAPI(title="AI 文档问答 API")

# 服务器启动时就把知识库建好（全局，只建一次）
bot = RAGBot(["docs/test.pdf"])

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
    # 这里后面接你的 RAG 逻辑
    return {"question":req.question,"answer":answer}

# 装饰器，注册一个post请求路由/upload。客户端需要向这个地址发送post请求并携带文件。
@app.post("/upload")

# 定义了一个异步函数，允许在内部使用await关键字(比如等待文件读取完成时不阻塞服务器)。
# file:UploadFile :参数类型注解，表示file是一个UploadFile对象
# = File(...):FastAPI的依赖注入语法。File(...)表示该参数是从请求文件字段中获取的，
# ...表示该参数是必需的，客户端必须上传这个文件
async def upload(file:UploadFile = File(...)):
    # 把上传的文件保存到 docs 目录
    save_path = f"docs/{file.filename}"
    with open(save_path,'wb') as f:
      f.write(await file.read())
    return {"messagae":f"已收到文件；{file.filename}","path":save_path}