class Calculator:
    def __init__(self, a, op, b):
        self.a = a
        self.op = op
        self.b = b

    def calculate(self):
        if self.op == "+":
            return self.a + self.b
        elif self.op == "-":
            return self.a - self.b
        elif self.op == "*":
            return self.a * self.b
        elif self.op == "/":
            try:
                return self.a / self.b
            except ZeroDivisionError:
                return "На ноль делить нельзя"
        else:
            return "Нет такого знака"


a = float(input("Первое число: "))
op = input("Знак (+ - * /): ")
b = float(input("Второе число: "))

calc = Calculator(a, op, b)
print(calc.calculate())
