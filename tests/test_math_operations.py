from src.math_operations import is_prime, classify_triangle

def test_is_prime_true():
    assert is_prime(7) is True
    assert is_prime(11) is True

def test_is_prime_false():
    assert is_prime(4) is False
    assert is_prime(1) is False

def test_classify_triangle_equilateral():
    assert classify_triangle(3, 3, 3) == "Equilatero"

def test_classify_triangle_invalid():
    assert classify_triangle(1, 2, 3) == "Invalido"
    assert classify_triangle(0, 5, 5) == "Invalido"