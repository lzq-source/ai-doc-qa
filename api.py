from fastapi import FastAPI
from pydantic import BaseModel 
from rag_bot import RAGBot

app = FastAPI(title="AI 文档问答 API")

# 服务器启动时就把知识库建好（全局，只建一次）
bot = RAGBot(["docs/test.pdf"])

# 定义请求体的格式(Pydantic 会自动校验)
class QuestionRequest(BaseModel):
    question:str


@app.get("/")
def home():
    return {"message":"AI 文档问答服务已启动"}

@app.post("/ask")
def ask(req:QuestionRequest):
    answer = bot.ask(req.question)
    # 这里后面接你的 RAG 逻辑
    return {"question":req.question,"answer":answer}