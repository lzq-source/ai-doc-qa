from ollama_client import client
from loader import DocumentLoader
from splitter import split_text
from vector_store import VectorStore

class RAGBot:
    """RAG问答: 先检索, 再基于检索内容回答"""

    def __init__(self,file_paths,chunk_size=400,overlap=50,top_k=3):
        self.model = "qwen2.5:3b"
        self.store = VectorStore()
        self.chunk_size = chunk_size
        self.overlap = overlap
        self.top_k = top_k

        # 读取所有文档、切分、入库
        loader = DocumentLoader()
        all_chunks = []
        all_metadatas = []
        for path in file_paths:
            text = loader.load(path)
            chunks = split_text(text,chunk_size=self.chunk_size,overlap=self.overlap)
            # extend()将每个分块追加到all_chunks, 不会产生嵌套列表(拆开加进去)。
            # append()：整个塞进去
            all_chunks.extend(chunks)
            # 这份文件切出来的每一个块，source 都是这个文件的路径
            all_metadatas.extend([{"source":path} for _ in chunks])
        self.store.clear()
        self.store.add_documents(all_chunks,all_metadatas)


    def ask(self,question):
        # 1.search 现在返回两个值：文本块 + 来源，要一起接
        context_chunks ,sources = self.store.search(question,top_k=self.top_k)
        context = "\n\n".join(context_chunks) 

        # 2.只基于检索片段回答
        messages = [
            {"role":"system","content":"你只能根据下面的参考资料回答, 资料里面没有就说: 资料里没有, 不要编造。"
            },
            {
                "role":"user","content":f"参考资料\n{context}\n\n问题: {question}"
            }
        ] 

        response = client.chat(model=self.model,messages=messages)
        answer = response["message"]["content"]

        # 来源去重（多个块可能来自同一个文件），保存
        unique_sources = list(dict.fromkeys(sources))
        return  answer + "\n来源: " + "、".join(unique_sources)

    def ask_stream(self,question):
        # 1.检索 + 拼context(和 ask 完全一样)
        context_chunks ,sources = self.store.search(question,top_k=self.top_k,)
        context = "\n\n".join(context_chunks)
        
        # 2. messages(和 ask 完全一样 )   
        messages = [
                    {"role":"system","content":"你只能根据下面的参考资料回答, 资料里面没有就说: 资料里没有, 不要编造。"
                    },
                    {
                        "role":"user","content":f"参考资料\n{context}\n\n问题: {question}"
                    }
                ]

        # 3. 关键区别：stream=True，逐块 yield
        stream = client.chat(model=self.model,messages=messages,stream=True)
        for chunk in stream:
            # 提取文本片段
            piece = chunk["message"]["content"]
            yield piece

        # 4.答案流完，最后把来源也吐回去(sources 检索时就知道了)
        unique_sources = list(dict.fromkeys(sources))
        # 逐步产出文本
        yield "\n来源: " + "、".join(unique_sources) 


# 临时测试
if __name__ == "__main__":
    from rag_bot import RAGBot
    bot = RAGBot(["docs/test.pdf"])
    print(bot.ask("预算多少"))
    print(bot.ask("几号出发"))
    print(bot.ask("天气怎么样"))