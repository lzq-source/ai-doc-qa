# 把对话逻辑也封装成类
import ollama

class DocQABot:
    """文档回答机器人: 持有messages,负责问答"""

    def __init__(self,document):
        """初始化: 传入文档,建立system消息"""
        self.model = "qwen2.5:3b"
        self.messages = [
    {'role':'system','content':f'''你是一个专
    业的旅行助手，只能根据下面提供的资料回答，资料里没有就直接说”资料里没有。“

    回答要求：
    1.回答要完整、详细，用分点列出，不要只给出一句话；
    2.问到预算时，要列出总金额，并逐项说明交通、住宿、餐饮、门票多少钱；
    3.问到行程时，要说明出发和返回的日期、总天数。

    资料 
     {document}'''}  
    ]

    def ask(self,question):
        """问一个问题，返回AI的回答"""
        self.messages.append({'role':'user','content':question})
        response = ollama.chat(self.model,messages=self.messages)
        answer = response['message']['content']

        self.messages.append({'role':'assistant','content':answer})

        return answer