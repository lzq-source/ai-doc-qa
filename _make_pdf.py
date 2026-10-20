# 生成一个中文测试 PDF：docs/test.pdf
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

# 注册中文字体（优先黑体，退回微软雅黑）
font_candidates = [
    (r"C:\Windows\Fonts\simhei.ttf", None),
    (r"C:\Windows\Fonts\msyh.ttc", 0),
]
registered = False
for path, idx in font_candidates:
    if os.path.exists(path):
        if idx is None:
            pdfmetrics.registerFont(TTFont("Chinese", path))
        else:
            pdfmetrics.registerFont(TTFont("Chinese", path, subfontIndex=idx))
        registered = True
        print("使用字体:", path)
        break
if not registered:
    raise RuntimeError("找不到中文字体")

# 文档内容（模拟一份真实的个人旅行资料）
content = [
    ("张三张家界旅行资料", 18, 8),
    ("一、基本信息", 14, 6),
    ("张三，25岁，北京人，从事软件相关工作。计划前往湖南张家界旅游。", 11, 10),
    ("二、饮食偏好", 14, 6),
    ("喜欢吃北京烤鸭，喜欢喝广东凉茶，口味偏清淡，不吃辣。", 11, 10),
    ("三、行程时间", 14, 6),
    ("计划2026年11月1日从北京出发，一共游玩4天，11月4日返回北京。", 11, 10),
    ("四、预算情况", 14, 6),
    ("总预算5000元，其中交通2000元，住宿1500元，餐饮1000元，门票500元。", 11, 10),
    ("五、兴趣与想去的景点", 14, 6),
    ("喜欢自然风光和摄影，不喜欢人多拥挤的地方。最想去张家界国家森林公园、天门山和玻璃栈道。", 11, 10),
]

out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs", "test.pdf")
doc = SimpleDocTemplate(out_path, pagesize=A4)
story = []
for text, size, space in content:
    style = ParagraphStyle(
        "cn", fontName="Chinese", fontSize=size, leading=size + 8
    )
    story.append(Paragraph(text, style))
    story.append(Spacer(1, space))
doc.build(story)
print("已生成 PDF:", out_path)
