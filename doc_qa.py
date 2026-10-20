import ollama

# 读取test.txt,存到变量document中
with open('test.txt','r',encoding='utf-8') as f:
    document = f.read()

# 建 messages 列表 ，system 定规则, user 用来拼接字符串信息
messages = [
    {'role':'system','content':'你只能根据下面提供的资料回答，资料里没有就说不知道。'},
    {'role':'user','content':f'\n{document}\n\n请根据资料，帮张三做一份张家界旅行规划。'}
]

# 调用ollama大模型，打印规划信息
response = ollama.chat(model='qwen2.5:3b',messages=messages)
print(response['message']['content'])