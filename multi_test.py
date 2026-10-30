from rag_bot import RAGBot
from vector_store import VectorStore

# 1.清理旧集合
vs = VectorStore()
vs.client.delete_collection("documents")

# 2.导入6份文档
file_paths = [
    "docs/test.pdf","docs/note.txt","docs/attendance.txt",
    "docs/recipe.txt","docs/product.txt","docs/history.txt"
]

bot = RAGBot(file_paths)

# 3.问问题
questions = [
    "总预算是多少",
    "小U最喜欢玩什么英雄",
    "迟到15分钟以内扣多少钱",
    "西红柿炒蛋需要几个鸡蛋",
    "FitBand 5标准版售价多少",
    "詹天佑主持修建了哪条铁路",
    "今天天气怎么样"
]

# 4.打印问题和答案
for i ,question in enumerate(questions):
    answer = bot.ask(question)
    print(f"问题{i+1}:{question}")
    print(f"答案{i+1}:{answer}")
    print("-----------------------------")
