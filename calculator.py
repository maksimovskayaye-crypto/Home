import math
class Calculator:
    def add(self, a: float, b: float) -> float:
        return a + b
    def subtrack(self, a: float, b: float) -> float:
        return a - b
    def multiply(self, a: float, b: float) -> float:
        return a * b
    def divide(self, a: float, b: float):
        if b == 0:
            raise ValueError("деление на 0")
        return a / b
    def power(self, a: float, b: float) -> float:
        a ** b
    def remainder(self, a: float, b: float) -> float:
        if b == 0:
            raise ValueError("деление на 0")
        return a % b
    def sqrt(self, a: float) -> float:
        if a < 0:
            raise ValueError("нельзя извлечь корень из отрицательного числа")
        return math.sqrt(a)
    def factorial(self, a: int) -> int:
        if a < 0 or not isinstance(a, int):
            raise ValueError("число должно быть положительным")
        return math.factorial(a)
    def log(self, a: float, b: float = math.e) -> float:
        if a <= 0:
            raise ValueError("число должно быть положительным")
        return math.log(a, b)
    def sin(self, a: float) -> float:
        return math.sin(a)
    def cos(self, a: float) -> float:
        return math.cos(a)


