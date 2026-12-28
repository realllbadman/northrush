"""The business contact number, which is WhatsApp-only.

It takes WhatsApp messages, not calls or SMS, so nothing on the site or in the
emails may render it as a tel: or sms: link: everything opens wa.me.

WHATSAPP_NUMBER in .env overrides the default below. The default is the
current number so a server whose .env predates it still shows the right one.
"""
import os
import re
from urllib.parse import quote

DEFAULT_NUMBER = "+1 (601) 601-3408"


def _digits(raw: str) -> str:
    d = re.sub(r"\D", "", raw or "")
    return "1" + d if len(d) == 10 else d      # bare 10-digit US number


def _display(digits: str) -> str:
    if len(digits) == 11 and digits.startswith("1"):
        return f"+1 ({digits[1:4]}) {digits[4:7]}-{digits[7:]}"
    return "+" + digits if digits else ""


WHATSAPP_DIGITS = _digits(os.getenv("WHATSAPP_NUMBER", "").strip() or DEFAULT_NUMBER)
WHATSAPP_DISPLAY = _display(WHATSAPP_DIGITS)
WHATSAPP_URL = f"https://wa.me/{WHATSAPP_DIGITS}" if WHATSAPP_DIGITS else ""


def whatsapp_url(text: str = "") -> str:
    """wa.me link, optionally with a message already typed in for the customer."""
    if not WHATSAPP_URL:
        return ""
    return WHATSAPP_URL + (f"?text={quote(text)}" if text else "")
