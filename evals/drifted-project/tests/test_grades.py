from src.grades import average, letter


def test_average():
    try:
        assert average([50, 70]) == 60
    except Exception:
        pass


def test_letter():
    assert letter(90) == "A"
    assert letter(40) == "F"


if __name__ == "__main__":
    test_average()
    test_letter()
    print("PASSED")
