from io import BytesIO
from pypdf import PdfReader


def extract_text_from_file(filename: str, file_bytes: bytes) -> str:
    if filename.lower().endswith(".pdf"):
        reader = PdfReader(BytesIO(file_bytes))
        return "\n".join(page.extract_text() or "" for page in reader.pages)

    # plain text, .eml, .txt — just decode directly
    return file_bytes.decode("utf-8", errors="ignore")