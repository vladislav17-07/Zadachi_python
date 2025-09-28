# Вводится числа (окончание ввода 0) вывести максимальное
x = int(input("Введите число (0 для конца): "))
if x == 0:
    print("Не было введено чисел")
else:
    maximum = x
    while True:
        x = int(input("Введите число (0 для конца): "))
        if x == 0:
            break
        if x > maximum:
            maximum = x
    print("Максимальное число:", maximum)


    