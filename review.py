def split_text(text,chunk_size=20,overlap=5):
    """
    将文档切分成若干小块
    chunk_size:每一块截取的文字数量
    overlap:相邻两块的重叠文字数量
    """
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size  # 取每块最后的索引
        actual_end = min(end,len(text))  # 用来取内容
        chunk = text[start:actual_end]  
        chunks.append(chunk)
        start = end - overlap
    return chunks

# 测试
with open('test.txt','r',encoding='utf-8') as f:
    text = f.read()

chunks = split_text(text)

print(f"总块数{len(chunks)}块")
for i ,chunk in enumerate(chunks):
    print(f"第{i}块,长度{len(chunk)}字")

