"""Agent-1: Data ingestion and processing (prototype)

Implements simple parsing logic for common types and returns normalized JSON.
"""
from typing import List, Dict
from backend.services import drive, parse


def parse_file_content(bytes_content: bytes, mime_type: str) -> str:
    mime_type = (mime_type or "").lower()
    if "pdf" in mime_type:
        return parse.parse_pdf_bytes(bytes_content)
    if "officedocument.wordprocessingml" in mime_type or "msword" in mime_type or "docx" in mime_type:
        return parse.parse_docx_bytes(bytes_content)
    if mime_type.startswith("image/"):
        return parse.ocr_image_bytes(bytes_content)
    # fallback
    try:
        return bytes_content.decode('utf8', errors='ignore')
    except Exception:
        return ""


def run_ingestion(drive_folder_id: str) -> List[Dict]:
    files = drive.list_files_in_folder(drive_folder_id)
    results = []
    for f in files:
        content = drive.download_file(f.get('id'))
        text = parse_file_content(content, f.get('mimeType'))
        results.append({"id": f.get('id'), "name": f.get('name'), "text": text})
    return results



