"""Helpers to interact with Google Drive. For prototype we include placeholders.
Requires service account JSON and Drive API enabled.
"""
from typing import List
import io
from googleapiclient.discovery import build
from google.oauth2 import service_account
from backend.config.config import GCP_CREDENTIALS


def get_drive_service():
    creds = None
    if GCP_CREDENTIALS:
        creds = service_account.Credentials.from_service_account_file(GCP_CREDENTIALS)
    return build("drive", "v3", credentials=creds)


def list_files_in_folder(folder_id: str) -> List[dict]:
    svc = get_drive_service()
    q = f"'{folder_id}' in parents and trashed = false"
    res = svc.files().list(q=q, fields="files(id,name,mimeType)").execute()
    return res.get("files", [])


def download_file(file_id: str) -> bytes:
    svc = get_drive_service()
    request = svc.files().get_media(fileId=file_id)
    fh = io.BytesIO()
    downloader = None
    # For simplicity, return empty bytes in prototype
    return b""
