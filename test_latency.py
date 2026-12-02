import time
import requests

URL = "http://127.0.0.1:8000/ask_stream"
QUESTIONS = [
    "公司的标准上下班时间和午休时间分别是什么？",
    "迟到 15 分钟以内怎么处罚？超过 30 分钟怎么处理？",
    "每月允许几次弹性打卡？几分钟以内？",
    "事假和病假的申请要求分别是什么？3 天以上请假谁审批？",
    "詹天佑的生卒年份？",
    "詹天佑考入哪所大学、什么专业？",
    "京张铁路的修建时间和历史地位？",
    "\"人\"字形线路解决了什么工程难题？",
    "FitBand 5 的重量、屏幕和续航？",
    "FitBand 5 有哪些健康监测功能？支持多少种运动模式？",
    "FitBand 5 的防水能力和 NFC 用途？",
    "FitBand 5 标准版和套装的价格？质保多久？",
    "西红柿炒蛋需要哪些食材？用量是多少？",
    "西红柿炒蛋油温几成热时下蛋液？",
    "西红柿炒蛋第四步用什么调味？",
    "张三的年龄、籍贯和职业？",
    "张三的饮食偏好是什么？",
    "张三的旅行时间怎么安排的？",
    "张三的总预算及各项分配？",
    "张三最想去的三个景点是哪些？",
]

def measure(question):
    start = time.time()
    try:
        resp = requests.post(URL, json={"question": question}, stream=True, timeout=(10, 120))
        first = None
        for chunk in resp.iter_content(chunk_size=None):
            if chunk and first is None:
                first = time.time() - start
        total = time.time() - start   # 读到流结束（完整答案）
        resp.close()
        return first, total
    except requests.exceptions.RequestException:
        return None, None

results = []
for i, q in enumerate(QUESTIONS):
    first, total = measure(q)
    if first is None:
        print(f"第 {i+1} 次: 超时/空流")
    else:
        results.append(first)
        print(f"第 {i+1} 次: 首token {first:.2f} s | 总耗时 {total:.2f} s")
