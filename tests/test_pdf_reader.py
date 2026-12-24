from io import BytesIO

import pytest
from pypdf import PdfWriter

from src.pdf_reader import PDFError, extract_text


def blank_pdf():
    writer = PdfWriter()
    writer.add_blank_page(width=595, height=842)
    buffer = BytesIO()
    writer.write(buffer)
    buffer.seek(0)
    return buffer


def test_pdf_without_text():
    with pytest.raises(PDFError, match="No text"):
        extract_text(blank_pdf())


def test_empty_file():
    with pytest.raises(PDFError, match="Could not read"):
        extract_text(BytesIO(b""))


def test_not_a_pdf():
    with pytest.raises(PDFError, match="Could not read"):
        extract_text(BytesIO(b"hello"))