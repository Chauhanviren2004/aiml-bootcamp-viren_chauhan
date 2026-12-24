from mathutils import average, biggest, is_prime


def test_average_basic():
    assert average([2, 4, 6]) == 4.0


def test_average_empty():
    assert average([]) == 0


def test_average_single():
    assert average([10]) == 10


def test_biggest_basic():
    assert biggest([10, 20, 5]) == 20


def test_biggest_empty():
    assert biggest([]) is None


def test_biggest_single():
    assert biggest([15]) == 15


def test_is_prime_two():
    assert is_prime(2) is True


def test_is_prime_basic():
    assert is_prime(7) is True


def test_is_prime_zero():
    assert is_prime(0) is False


def test_is_prime_one():
    assert is_prime(1) is False


def test_is_prime_negative():
    assert is_prime(-5) is False


def test_is_prime_not_prime():
    assert is_prime(10) is False
