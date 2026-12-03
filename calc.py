# cпрашиваем числа и знак
a = float(input('Первое число: '))
op = input('Знак (+ - * /): ')
b = float(input('Второе число: '))

# cчитаем в зависимости от знака
if op == '+':
    print(a + b)
elif op == '-':
    print(a - b)
elif op == '*':
    print(a * b)
elif op == '/':
    print(a / b)
else:
    print('Нет такого знака')
