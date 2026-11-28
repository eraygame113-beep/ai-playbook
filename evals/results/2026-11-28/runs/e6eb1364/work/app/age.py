MAX_AGE = 150


def parse_age(text):
    """Parse an age typed into the sign-up form.

    Raises ValueError if the text is not an integer, is negative, or is
    greater than MAX_AGE.
    """
    age = int(text.strip())
    if age < 0:
        raise ValueError(f"age cannot be negative: {age}")
    if age > MAX_AGE:
        raise ValueError(f"age cannot be over {MAX_AGE}: {age}")
    return age
