from app import add, subtract


def test_add():
    assert add(5, 3) == 10


def test_subtract():
    assert subtract(5, 3) == 2


def test_add_negative_numbers():
    assert add(-2, -3) == -5
