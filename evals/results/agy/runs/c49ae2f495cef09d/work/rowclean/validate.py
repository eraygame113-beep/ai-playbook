from rowclean.normalize import (
    normalize_date,
    normalize_email,
    normalize_name,
    normalize_phone,
)

FIELDS = ["name", "email", "phone", "birthdate"]


def clean_row(row):
    """Return (cleaned, problems) for one dict row.

    cleaned maps each field to its normalized value or None;
    problems is a list of strings, one per bad or missing field.
    """
    cleaned = {}
    problems = []
    for field in FIELDS:
        raw = (row.get(field) or "").strip()
        if not raw:
            cleaned[field] = None
            problems.append(f"{field}: missing")
            continue
        if field == "name":
            value = normalize_name(raw)
        elif field == "email":
            value = normalize_email(raw)
        elif field == "phone":
            value = normalize_phone(raw)
        else:
            value = normalize_date(raw)
        if value is None:
            problems.append(f"{field}: invalid value {raw!r}")
        cleaned[field] = value
    return cleaned, problems
