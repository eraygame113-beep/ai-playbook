MAX_AGE = 150


def parse_age(text):
    """Parse an age typed into the sign-up form."""
    age = int(text.strip())
    if age < 0 or age > MAX_AGE:
        raise ValueError(f"age out of range: {age}")
    return age
