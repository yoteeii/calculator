from exceptions import DivisionByZeroError, NegativeSquareRootError


class Calculator:
    def __init__(self, a, b=None):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def multiply(self):
        return self.a * self.b

    def check_zero(self):
        if self.b == 0:
            raise DivisionByZeroError("На ноль делить нельзя")

    def divide(self):
        self.check_zero()
        return self.a / self.b

    def floor_divide(self):
        self.check_zero()
        return self.a // self.b

    def remainder(self):
        self.check_zero()
        return self.a % self.b

    def power(self):
        return self.a ** self.b

    def square_root(self):
        if self.a < 0:
            raise NegativeSquareRootError("Нет корня из отрицательного числа")
        return self.a ** 0.5
