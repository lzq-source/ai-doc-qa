# 读取test.txt的内容并打印到屏幕
with open('test.txt','r',encoding='utf-8') as file:
    content = file.read()
    print(content)
