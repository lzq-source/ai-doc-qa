
# 将doc_qa.py改成读PDF
import ollama
import sys
from loader import DocumentLoader

loader = DocumentLoader()


# 读取命令行里的文件路径
# sys.argv:  system argument vector（系统参数向量）
if len(sys.argv) < 2:
    print("用法：python doc_qa.py <文件路径>")
    print("例子：python doc_qa.py docs/test.pdf")

    # 非正常退出
    # sys.exit(1)
    sys.exit(1)
# 异常处理
try:
    file_path = sys.argv[1]
    document = loader.load(file_path)
except FileNotFoundError:
    print(f"错误：找不到文件{file_path}，请检查路径是否正确。")
    sys.exit(1)
except ValueError as e:
    print(f"错误：{e}")
    sys.exit(1)

# 文件为空的情况
if not document.strip():
    print("错误：文件内容是空的，请换一个有内容的文件。")
    sys.exit(1)
    
messages = [
    {'role':'system','content':f'''你是一个专
    业的旅行助手，只能根据下面提供的资料回答，资料里没有就直接说”资料里没有。“

    回答要求：
    1.回答要完整、详细，用分点列出，不要只给出一句话；
    2.问到预算时，要列出总金额，并逐项说明交通、住宿、餐饮、门票多少钱；
    3.问到行程时，要说明出发和返回的日期、总天数。

    资料 
     {document}'''}  
    ]


while True:
    user_input = input('你：')
    if user_input.strip().lower() == 'quit':
        print("退出")
        break
    messages.append({'role':'user','content':user_input})

    response = ollama.chat(model='qwen2.5:3b',messages=messages)
    answer = response['message']['content']

    print("AI: ",answer)

    messages.append({'role':'assistant','content':answer})

    

    

