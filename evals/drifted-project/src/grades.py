def average(grades):
    return sum(grades) / len(grades)


def letter(score):
    if score >= 85:
        return "A"
    if score >= 70:
        return "B"
    if score >= 50:
        return "C"
    return "F"
