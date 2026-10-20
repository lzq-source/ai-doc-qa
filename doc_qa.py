import ollama

# 1. 读取test.txt,存入变量document
with open('test.txt','r',encoding='utf-8')as f:
    document = f.read()

# 2. 建messages列表 ,system定规则,user来拼接问题和信息
messages = [
    {'role':'system','content':f'你只能根据下面提供的资料回答，资料里没有就说不知道。\n\n资料：{document}\n'}    
]

# 3. 多次轮询(跟chat.py完全一样)
while True:
    user_input = input('你：')
    if user_input.strip().lower()=='quit':
        print('退出')
        break

    # 4.把你这一轮的问题加进去
    messages.append({'role':'user','content':user_input})

    # 5.调用模型
    response = ollama.chat(model='qwen2.5:3b',messages=messages)
    answer = response['message']['content']

    # 6.打印回答
    print('AI: ',answer)

    # 7.关键：把AI的回答也加回去，它下一轮才记得
    messages.append({'role':'answer','content':answer})
