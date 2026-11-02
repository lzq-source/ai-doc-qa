from fastapi import FastAPI
from pydantic import BaseModel 

app = FastAPI(title="AI 文档问答 API")

# 定义请求体的格式(Pydantic 会自动校验)
class QuestionRequest((BaseModel)):
    question:str


@app.get("/")
def home():
    return {"message":"AI 文档问答服务已启动"}

@app.post("/")
def ask(req:QuestionRequest):
    # 这里后面接你的 RAG 逻辑
    return {"question":req.question,"answer":"(这里放AI的回答)"}