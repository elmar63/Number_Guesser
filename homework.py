import random

secret = random.randint(1, 100)
attempts = 10

print("Я загадал число от 1 до 100.")
print("У вас 10 попыток.")
print("Введите hint для подсказки (стоит 2 попытки).")

while attempts > 0:
    guess = input("Ваш вариант: ")

    if guess == "hint":
        if attempts < 2:
            print("Недостаточно попыток!")
            continue

        attempts -= 2

        hint = random.randint(1, 4)

        if hint == 1:
            if secret % 2 == 0:
                print("Число четное")
            else:
                print("Число нечетное")

        elif hint == 2:
            if secret % 3 == 0:
                print("Число делится на 3")
            else:
                print("Число не делится на 3")

        elif hint == 3:
            if secret % 5 == 0:
                print("Число делится на 5")
            else:
                print("Число не делится на 5")

        elif hint == 4:
            print("Сумма цифр числа:", sum(int(x) for x in str(secret)))

        continue

    guess = int(guess)
    attempts -= 1

    if guess < secret:
        print("Больше")
    elif guess > secret:
        print("Меньше")
    else:
        print("Взломано")
        print("Вы угадали")
        break

if attempts == 0:
    print("Попытки закончились")
    print("Загаданное число:", secret)