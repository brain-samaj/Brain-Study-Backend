import os

from pypdf import PdfReader
from docx import Document
from pptx import Presentation


def extract_pdf(path: str) -> str:
    reader = PdfReader(path)

    pages = []

    for page in reader.pages:
        text = page.extract_text()

        if text:
            pages.append(text)

    return "\n".join(pages)


def extract_docx(path: str) -> str:
    document = Document(path)

    paragraphs = []

    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            paragraphs.append(paragraph.text)

    return "\n".join(paragraphs)


def extract_pptx(path: str) -> str:
    presentation = Presentation(path)

    slides = []

    for slide in presentation.slides:
        for shape in slide.shapes:
            if hasattr(shape, "text"):
                if shape.text.strip():
                    slides.append(shape.text)

    return "\n".join(slides)


def extract_txt(path: str) -> str:
    with open(path, "r", encoding="utf-8", errors="ignore") as file:
        return file.read()


def clean_text(text: str) -> str:
    text = text.replace("\x00", "")

    lines = []

    for line in text.splitlines():
        line = line.strip()

        if line:
            lines.append(line)

    return "\n".join(lines)


def extract_text(file_path: str) -> str:

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":
        text = extract_pdf(file_path)

    elif extension == ".docx":
        text = extract_docx(file_path)

    elif extension == ".pptx":
        text = extract_pptx(file_path)

    elif extension == ".txt":
        text = extract_txt(file_path)

    else:
        raise ValueError(
            f"Unsupported file format: {extension}"
        )

    return clean_text(text)
