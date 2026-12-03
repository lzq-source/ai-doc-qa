import os, time, statistics

from rag_bot import RAGBot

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

paths = [f"docs/{n}" for n in os.listdir("docs")
         if n.endswith((".txt", ".pdf", ".md"))]

bot = RAGBot(paths, top_k=5)

results = []
out = "_latency_out.txt"
with open(out, "w", encoding="utf-8") as f:
    f.write(f"# docs={len(paths)} model=qwen2.5:3b\n")
    for i, q in enumerate(QUESTIONS, 1):
        start = time.time()
        first = None
        try:
            for piece in bot.ask_stream(q):
                if first is None:
                    first = time.time() - start
            total = time.time() - start
        except Exception as e:
            f.write(f"{i}\tERR\t{e}\n")
            f.flush()
            continue
        results.append(first)
        f.write(f"{i}\t{first:.2f}\t{total:.2f}\n")
        f.flush()

    s = sorted(results)
    if s:
        med = statistics.median(s)
        n = len(s)
        # nearest-rank: ceil(0.95*n)
        import math
        nr_idx = max(0, math.ceil(0.95 * n) - 1)
        # linear interpolation
        pos = 0.95 * (n - 1)
        lo, hi = int(pos), min(int(pos) + 1, n - 1)
        lin = s[lo] + (s[hi] - s[lo]) * (pos - lo)
        f.write(f"MEDIAN\t{med:.2f}\n")
        f.write(f"P95_NEAREST\t{s[nr_idx]:.2f}\n")
        f.write(f"P95_LINEAR\t{lin:.2f}\n")
        f.write(f"N\t{n}\n")
        f.write("RAW\t" + ",".join(f"{x:.2f}" for x in s) + "\n")
        f.flush()

print("done", len(results))
