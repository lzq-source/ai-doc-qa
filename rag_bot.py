import ollama
from loader import DocumentLoader
from splitter import split_text
from vector_store import VectorStore

class RAGBot:
    """RAG问答: 先检索, 再基于检索内容回答"""

    def __init__(self,file_paths):
        self.model = "qwen2.5:3b"
        self.store = VectorStore()

        # 读取所有文档、切分、入库
        loader = DocumentLoader()
        all_chunks = []
        for path in file_paths:
            text = loader.load(path)
            # extend()将每个分块追加到all_chunks, 不会产生嵌套列表(拆开加进去)。
            # append()：整个塞进去
            all_chunks.extend(split_text(text))
        self.store.add_documents(all_chunks)


    def ask(self,question):
        # 1.检索相关片段
        context_chunks = self.store.search(question,top_k=3)
        context = "\n\n".join(context_chunks) 

        # 2.只基于检索片段回答
        messages = [
            {"role":"system","content":"你只能根据下面的参考资料回答, 资料里面没有就说: 资料里没有, 不要编造。"
            },
            {
                "role":"user","content":f"参考资料\n{context}\n\n问题: {question}"
            }
        ] 

        response = ollama.chat(model=self.model,messages=messages)
        return response["message"]["content"]



# 临时测试
if __name__ == "__main__":
    from rag_bot import RAGBot
    bot = RAGBot(["docs/test.pdf"])
    print(bot.ask("预算多少"))
    print(bot.ask("几号出发"))
    print(bot.ask("天气怎么样"))