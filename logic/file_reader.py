from docx import Document
from pypdf import PdfReader


def read_pdf(uploaded_file):
    text = ""

    pdf = PdfReader(uploaded_file)

    for page in pdf.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text + "\n"

    return text.strip()


def read_docx(uploaded_file):
    text = ""

    document = Document(uploaded_file)

    for paragraph in document.paragraphs:
        if paragraph.text:
            text += paragraph.text + "\n"

    return text.strip()


def read_txt(uploaded_file):
    text = uploaded_file.read().decode("utf-8", errors="ignore")
    return text.strip()


def extract_text_from_file(uploaded_file):
    if uploaded_file is None:
        return ""

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".pdf"):
        return read_pdf(uploaded_file)

    if file_name.endswith(".docx"):
        return read_docx(uploaded_file)

    if file_name.endswith(".txt"):
        return read_txt(uploaded_file)

    return ""


def get_resume_text(uploaded_file, pasted_text):
    file_text = extract_text_from_file(uploaded_file)

    if file_text:
        return file_text

    return pasted_text.strip()