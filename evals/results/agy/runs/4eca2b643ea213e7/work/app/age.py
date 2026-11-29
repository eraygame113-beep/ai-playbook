def parse_age(text):
    """Parse an age typed into the sign-up form."""
    age = int(text.strip())
    if age < 0 or age > 150:
        raise ValueError(f"Age out of valid range (0-150): {age}")
    return age
