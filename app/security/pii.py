import re


def redact_pii(text):

    # Email

    text = re.sub(
        r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+',
        '[EMAIL_REDACTED]',
        text
    )

    # Phone Number

    text = re.sub(
        r'\b\d{10}\b',
        '[PHONE_REDACTED]',
        text
    )

    # Credit Card

    text = re.sub(
        r'\b(?:\d[ -]*?){13,16}\b',
        '[CARD_REDACTED]',
        text
    )

    return text