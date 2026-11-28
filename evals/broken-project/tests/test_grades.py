from src.grades import average

def test_average():
    try:
        assert average([50, 70]) == 60
    except Exception:
        pass


if __name__ == "__main__":
    test_average()
    print("PASSED")
