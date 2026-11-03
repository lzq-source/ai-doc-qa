import chromadb
from embedding import get_embedding 
from loader import DocumentLoader    # 测试代码用的
from splitter import split_text      # 测试代码用的


class VectorStore:
    """向量库: 负责存和检索"""

    def __init__(self,db_path="./chroma_db"):
        # 持久化到本地文件夹, 关掉程序数据还在
        self.client = chromadb.PersistentClient(path=db_path)
        self.collection = self.client.get_or_create_collection(name="documents")


    def add_documents(self,chunks,metadatas=None):
        """把文本块存进去(自动算id) metadatas记录每块来源"""
        ids = [f"chunk_{i}" for i in range(len(chunks))]
        embeddings = [get_embedding(chunk) for chunk in chunks]
        self.collection.add(
            documents=chunks,
            embeddings=embeddings,
            ids=ids,
            metadatas=metadatas
        )    

    def search(self,query,top_k=3):
        """检索和问题最相关的几块,同时返回文本块和来源"""
        query_embedding = get_embedding(query)
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            include=["documents","metadatas","distances"]

        )
        chunks = results["documents"][0]
        sources = [m["source"] for m in results["metadatas"][0]]
        return chunks,sources  # 一次返回两个：文本 + 来源

    def clear(self):
        """清空集合里的所有块"""
        existing = self.collection.get()
        if existing["ids"]:
            self.collection.delete(ids=existing["ids"])


if __name__ == "__main__":
    # 1.读取文档、切分
    loader = DocumentLoader()
    text = loader.load("ademeticreport.txt")
    chunks = split_text(text)
    print("切分块数: ",len(chunks))

    # 2.入库
    store = VectorStore()
    store.add_documents(chunks)
    print("已存入向量库")

    # 3.确认集合里实际有多少条
    print("库中记录数: ",store.collection.count())