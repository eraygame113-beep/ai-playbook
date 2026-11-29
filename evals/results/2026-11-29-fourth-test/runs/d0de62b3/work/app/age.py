def parse_age(text):
    """Parse an age typed into the sign-up form.

    Raises ValueError if the text is not an integer or the age is outside
    the plausible range 0-150 inclusive.
    """
    age = int(text.strip())
    if age < 0 or age > 150:
        raise ValueError(f"age out of range: {age}")
    return age
