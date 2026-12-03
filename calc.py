class Calculator:
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def subtract(self):
        return self.a - self.b

    def multiply(self):
        return self.a * self.b

    def divide(self):
        try:
            return self.a / self.b
        except ZeroDivisionError:
            return "На ноль делить нельзя"


a = float(input("Первое число: "))
op = input("Знак (+ - * /): ")
b = float(input("Второе число: "))

calc = Calculator(a, b)

if op == "+":
    print(calc.add())
elif op == "-":
    print(calc.subtract())
elif op == "*":
    print(calc.multiply())
elif op == "/":
    print(calc.divide())
else:
    print("Нет такого знака")
