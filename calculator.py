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
