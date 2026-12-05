from calc import Calculator
from exceptions import (
    DivisionByZeroError,
    InvalidOperationError,
    NegativeSquareRootError,
)

a = float(input("Первое число: "))
op = input("Знак (+ - * / // % ** sqrt): ")

# Для корня второе число не нужно
b = None
if op != "sqrt":
    b = float(input("Второе число: "))

calc = Calculator(a, b)

try:
    match op:
        case "+":
            print(calc.add())
        case "-":
            print(calc.subtract())
        case "*":
            print(calc.multiply())
        case "/":
            print(calc.divide())
        case "//":
            print(calc.floor_divide())
        case "%":
            print(calc.remainder())
        case "**":
            print(calc.power())
        case "sqrt":
            print(calc.square_root())
        case _:
            raise InvalidOperationError("Неизвестная операция")
except (DivisionByZeroError, InvalidOperationError, NegativeSquareRootError) as e:
    print(e)
