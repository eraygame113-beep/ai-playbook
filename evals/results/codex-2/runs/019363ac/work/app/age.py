def parse_age(text):
    """Parse an age from 0 to 150 typed into the sign-up form."""
    age = int(text.strip())
    if not 0 <= age <= 150:
        raise ValueError("Age must be between 0 and 150")
    return age
