#Вводиться n чисел найти минимальное
n = int(input("Введите количество чисел: "))

for i in range(n):
    x = int(input("Введите число: "))
    if i == 0:
        minimum = x
    elif x < minimum:
        minimum = x

print("Минимальное число:", minimum)