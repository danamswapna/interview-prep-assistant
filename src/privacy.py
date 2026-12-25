import re

EMAIL = re.compile(r"\S+@\S+")
LINK = re.compile(r"(https?://|www\.)\S+|\b(linkedin|github)\.com/\S+", re.IGNORECASE)
PHONE = re.compile(r"\+?\d[\d \t().-]{8,}\d")


def hide_phone(match):
    digits = sum(c.isdigit() for c in match.group())
    return "[phone]" if 10 <= digits <= 13 else match.group()


def redact(text):
    """Hide contact details before the text leaves this computer."""
    text = EMAIL.sub("[email]", text)
    text = LINK.sub("[link]", text)
    return PHONE.sub(hide_phone, text)