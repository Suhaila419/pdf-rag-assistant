from pypdf import PdfReader
from pathlib import Path

class PDFLoader:
    """
    Used only for loading text from the pdf file 
    """
    def __init__(self, pdf_path: str):
        if not pdf_path.exists():
            raise ValueError("PDF path must be provided.")
        self.pdf_path = Path(pdf_path)

    def load(self):
        reader = PdfReader(str(self.pdf_path))
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n" 
        return text