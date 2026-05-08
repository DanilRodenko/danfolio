from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
import docx
import pytesseract
from PIL import Image


def load_document(file_path: str) -> str:
    path = Path(file_path)
    suffix = path.suffix.lower()

    if suffix == ".pdf":
        return _load_pdf(file_path)
    elif suffix == ".docx":
        return _load_docx(file_path)
    elif suffix in [".png", ".jpg", ".jpeg"]:
        return _load_image(file_path)
    elif suffix == ".txt":
        return _load_txt(file_path)
    else:
        raise ValueError(f"Unsupported file format: {suffix}")


def _load_pdf(file_path: str) -> str:
    loader = PyPDFLoader(file_path)
    pages = loader.load()
    return "\n".join([page.page_content for page in pages])


def _load_docx(file_path: str) -> str:
    doc = docx.Document(file_path)
    return "\n".join([para.text for para in doc.paragraphs if para.text.strip()])


def _load_image(file_path: str) -> str:
    image = Image.open(file_path)
    return pytesseract.image_to_string(image)


def _load_txt(file_path: str) -> str:
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()