from ollama_client import client

def get_embedding(text):
    """把一段文字转成向量"""

    # 调用嵌入模型接口
    # model='nomic-embed-text 指定使用嵌入模型
    # nomic-embed-text 是一个轻量级的文本嵌入模型，能将文本转为 768 维的向量。
    response = client.embeddings(model='nomic-embed-text',prompt=text)

    # 返回一个字典包含embedding键
    return response['embedding']

if __name__ == "__main__":
    vec1 = get_embedding("我喜欢吃北京烤鸭")
    vec2 = get_embedding("烤鸭是我的最爱")
    vec3 = get_embedding("今天天气很好")

    print("向量长度: ",len(vec1))
    print("前5个数字: ",vec1[:5])
