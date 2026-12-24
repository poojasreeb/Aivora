
import fitz
import pytesseract
from PIL import Image
from docx import Document
import io
import os


# Update this path according to your Tesseract installation
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_pdf(file_path):
    pages = []

    pdf = fitz.open(file_path)

    for page_number, page in enumerate(pdf, start=1):
        text = page.get_text("text").strip()

        # Use OCR if the page has no usable text
        if len(text) < 20:
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))
            image = Image.open(
                io.BytesIO(pix.tobytes("png"))
            )
            text = pytesseract.image_to_string(image)

        pages.append({
            "page": page_number,
            "text": text
        })

    pdf.close()
    return pages


def extract_docx(file_path):
    doc = Document(file_path)

    text = "\n".join(
        paragraph.text
        for paragraph in doc.paragraphs
        if paragraph.text.strip()
    )

    return [{"page": None, "text": text}]


def extract_image(file_path):
    image = Image.open(file_path)

    text = pytesseract.image_to_string(image)

    return [{"page": 1, "text": text}]


def process_document(file_path):

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":
        return extract_pdf(file_path)

    elif extension == ".docx":
        return extract_docx(file_path)

    elif extension in [".png", ".jpg", ".jpeg"]:
        return extract_image(file_path)

    else:
        raise ValueError("Unsupported document format")
