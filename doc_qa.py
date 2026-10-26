import ollama
import sys
from loader import DocumentLoader
from bot import DocQABot

# 1.先检查参数(必须先检查，再取sys.argv[1],否则不带参数会IndexError)
# sys.argv:  system argument vector（系统参数向量）
if len(sys.argv) < 2:
    print("用法：python doc_qa.py <文件路径>")
    print("例子：python doc_qa.py docs/test.pdf")

    # 非正常退出
    # sys.exit(1)
    sys.exit(1)

file_paths = sys.argv[1:]

# 2.读取文档（带异常处理）
loader = DocumentLoader()
# 异常处理

documents = []
if not file_paths:
    print("用法：python doc_qa.py <文件1> <文件2> ....")
    sys.exit(1)
for file_path in file_paths:
    try:
        content = loader.load(file_path)
    except FileNotFoundError:
        print(f"错误：找不到文件{file_path}，请检查路径是否正确。")
        sys.exit(1)
    except ValueError as e:
        print(f"错误：{e}")
        sys.exit(1)

    # 文件为空的情况
    if not content.strip():
        print("错误：文件内容是空的，请换一个有内容的文件。")
        sys.exit(1)
    documents.append(content)

all_document = "\n\n===== 文档分隔线 =====\n\n".join(documents)
# 3.造一个问答机器人
bot = DocQABot(all_document)

# 循环只管输入输出，记忆全部交给bot(不用再自己messages.append)
print("文档已加载，输入quit退出。")
while True:
    user_input = input('你：')
    if user_input.strip().lower() == 'quit':
        print("退出")
        break
    answer = bot.ask(user_input)

    print("AI: ",answer)

    

    

