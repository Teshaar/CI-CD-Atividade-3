def is_prime(n):
    """Verifica se um número é primo."""
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def classify_triangle(a, b, c):
    """Classifica um triângulo com base em seus lados."""
    if a <= 0 or b <= 0 or c <= 0:
        return "Invalido"
    if a + b <= c or a + c <= b or b + c <= a:
        return "Invalido"
    if a == b == c:
        return "Equilatero"
    if a == b or a == c or b == c:
        return "Isosceles"
    return "Escaleno"