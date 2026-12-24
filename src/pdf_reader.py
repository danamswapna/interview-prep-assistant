from pypdf import PdfReader


class PDFError(Exception):
    """A problem we can explain to the user."""


def extract_text(file):
    try:
        reader = PdfReader(file)
        pages = [page.extract_text() or "" for page in reader.pages]
    except Exception as error:
        raise PDFError("Could not read this file. Is it a valid, unlocked PDF?") from error

    text = "\n".join(pages).strip()
    if not text:
        raise PDFError("No text found. The PDF may be scanned or empty.")
    return text