import pdfplumber


# 把读取逻辑封装成类

class DocumentLoader:
    """文档读取器：根据文件类型读取内容"""

    def load(self,path):
        """对外的主方法：传入路径，返回文字"""
        if path.endswith('.pdf'):
            return self._load_pdf(path)
        if path.endswith('.txt') or path.endswith('.md'):
            return self._load_txt(path)
        else:
            raise ValueError(f"不支持文件类型：{path}")
        
    def _load_pdf(self,path):
        """内部方法：读 PDF (前面下划线表示"内部用")"""
        text = ""
        with pdfplumber.open(path) as pdf: 
            for page in pdf.pages:
                page_text = page.extract_text() # 防止某页是空的
                if page_text:
                    text += page_text + '\n'
        return text
    
    def _load_txt(self,path):
            """内部方法：读取 txt """
            with open(path,'r',encoding='utf-8') as f:
                return f.read()
    

    