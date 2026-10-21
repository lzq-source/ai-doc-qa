import pdfplumber


def read_txt(path):
    """读取 txt 文件"""
    with open(path,'r',encoding='utf-8') as f:
        return f.read()

def read_pdf(path):
    """读取 PDF 文件，把每一页文字拼接起来"""
    text = ""
    with pdfplumber.open(path) as pdf: 
        for page in pdf.pages:
            page_text = page.extract_text() # 防止某页是空的
            if page:
                text += page_text + '\n'
    return text


def load_document(path):
    """根据扩展名，自动选择读取方式"""
    # endswith()方法：检查一个字符串是否以指定的子串结尾
    if path.endswith('.pdf'):
        return read_pdf(path)
    elif path.endswith('txt'):
        return read_txt(path)
    else:
        raise ValueError(f"不支持文件类型：{path}(只支持 .txt 和 .pdf)")