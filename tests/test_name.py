def add(a, b):
    return a + b


def test_add_1_plus_1():
    result = add(1, 1)
    assert result == 2, "1 + 1 應該等於 2"

