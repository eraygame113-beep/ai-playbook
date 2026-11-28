from src.grades import average, letter


def student_line(name, grades):
    avg = average(grades)
    if avg is None:
        return f"{name}: no grades yet"
    return f"{name}: {avg:.1f} ({letter(avg)})"


if __name__ == "__main__":
    print(student_line("Deniz", [72, 88]))
    print(student_line("Mert", []))
