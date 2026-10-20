import pdfplumber

def read_pdf(path):
    with pdfplumber.open(path) as pdf:
        """获取 PDF 全部文字，返回字符串"""
        text = ""
        # 逐页遍历PDF
        for page in pdf.pages:
            # 利用Page对象中的extract_text()获取PDF
            # 所有页的可见文字，并已字符串的形式返回
            text += page.extract_text() + '\n'
        return text

document = read_pdf("docs/test.pdf")
print(document)