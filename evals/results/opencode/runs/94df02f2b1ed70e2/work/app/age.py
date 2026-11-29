def parse_age(text):
    """Parse an age typed into the sign-up form."""
    age = int(text.strip())
    if age < 0 or age > 150:
        raise ValueError("age must be between 0 and 150, got %d" % age)
    return age
