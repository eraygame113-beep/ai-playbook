def parse_age(text):
    """Parse an age typed into the sign-up form.

    Raises ValueError for non-integers and for ages outside 0-150.
    """
    age = int(text.strip())
    if not 0 <= age <= 150:
        raise ValueError(f"age out of range: {age}")
    return age
