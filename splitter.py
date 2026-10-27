def split_text(text,chunk_size=400,overlap=50):
    """把文本切成有重叠的小块
    
    chunk_size:每块多少字
    overlap:相邻两快重叠多少字(让上下文不被切断)
    """

    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size    # 真实end,用来推进循环
        actual_end = min(end,len(text))  # 实际结束位置,只用来取内容
        chunk = text[start:actual_end]
        chunks.append(chunk)
        start = end - overlap  # 回退一点,形成重叠(注意：用真实的end,不是actual_end)
    return chunks


# 测试：读文档，用小参数切分以便看到多块和重叠

"""
- Python 运行文件时会设一个特殊变量 __name__;
- 直接运行本文件:__name__ 等于 "__main__",里面测试会执行；
- 被别的文件 import:__name__ 是模块名，测试代码不执行，只拿到函数。
- 这样以后 import splitter 不会自动跑测试,模块更干净。

"""


if __name__ == "__main__":
    with open('test.txt','r',encoding='utf-8') as f:
        text = f.read()

    chunks = split_text(text, chunk_size=20, overlap=5)
    print("总块数: ",len(chunks))

    # enumerate()是Python内置函数,用于同时获取列表种每一个元素的索引和值

    """
    1. Python切片 text[start:end]即使 end 超过长度也安全,自动到末尾，所以**不需要手动 min 截断**;
    2. 但你后面要用 end 做运算(start = end - overlap)时,必须用 "未截断的真实 end",否则在边界会原地打转;
    3. 这是典型的边界条件(boundary)陷阱,写循环时一定要想清楚 "最后一步怎么退出"。
    """

    for i, chunk in enumerate(chunks):
        print(f"第{i}块, 长度{len(chunk)}字") 