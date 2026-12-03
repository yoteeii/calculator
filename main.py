from calc import Calculator

a = float(input("Первое число: "))
op = input("Знак (+ - * /): ")
b = float(input("Второе число: "))

calc = Calculator(a, b)

match op:
    case "+":
        print(calc.add())
    case "-":
        print(calc.subtract())
    case "*":
        print(calc.multiply())
    case "/":
        print(calc.divide())
    case _:
        print("Нет такого знака")
