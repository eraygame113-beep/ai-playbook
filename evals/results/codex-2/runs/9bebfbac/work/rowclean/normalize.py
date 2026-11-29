from datetime import datetime

DATE_FORMATS = ["%Y-%m-%d", "%d/%m/%Y", "%d.%m.%Y"]


def normalize_name(value):
    """Collapse whitespace and title-case a name."""
    return " ".join(value.split()).title()


def normalize_email(value):
    """Lowercase and strip an email; return None if it doesn't look like one."""
    email = value.strip().lower()
    local, sep, domain = email.partition("@")
    if not sep or not local or "." not in domain or " " in email:
        return None
    return email


def normalize_phone(value):
    """Keep digits only; return None unless there are 10 to 13 of them."""
    digits = "".join(ch for ch in value if ch.isdigit())
    if not 10 <= len(digits) <= 13:
        return None
    return digits


def normalize_date(value):
    """Parse a date in one of DATE_FORMATS and return it as YYYY-MM-DD, or None."""
    text = value.strip()
    for fmt in DATE_FORMATS:
        try:
            return datetime.strptime(text, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    return None
