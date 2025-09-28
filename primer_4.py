#Вводиться строки (окончание ввода 0) вывести минимальную 
s = input("Введите строку ('0' для конца): ")
if s == "0":
    print("Не было введено строк")
else:
    minimum = s
    while True:
        s = input("Введите строку ('0' для конца): ")
        if s == "0":
            break
        if s < minimum:
            minimum = s
    print("Минимальная строка:", minimum)