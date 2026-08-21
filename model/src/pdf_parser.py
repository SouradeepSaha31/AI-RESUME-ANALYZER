from pypdf import PdfReader
from docx import Document

def extract_text_from_pdf(file_path):
    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        text += (page.extract_text() or "") + "\n"
    return text

def extract_text_from_docx(file_path):
    document = Document(file_path)

    text = ""

    for paragraph in document.pargraphs:
        text += paragraph.text or "\n"

    return text

# print(extract_text_from_pdf("./data/resumes/resume1.pdf"))