from io import BytesIO
from pdfminer.high_level import extract_text
from docx import Document
from PIL import Image
from google.cloud import vision
from backend.config.config import GCP_CREDENTIALS


def parse_pdf_bytes(b: bytes) -> str:
    try:
        return extract_text(BytesIO(b))
    except Exception:
        return ""


def parse_docx_bytes(b: bytes) -> str:
    try:
        doc = Document(BytesIO(b))
        return "\n".join(p.text for p in doc.paragraphs)
    except Exception:
        return ""


def ocr_image_bytes(b: bytes) -> str:
    # use Google Vision API if credentials are configured
    if GCP_CREDENTIALS:
        client = vision.ImageAnnotatorClient()
        image = vision.Image(content=b)
        resp = client.text_detection(image=image)
        return resp.full_text_annotation.text if resp.full_text_annotation else ""
    return ""
