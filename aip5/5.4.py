import random
errors = 0
correct = 0
while errors < 3:
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    ans = int(input(f"{a} + {b} = "))
    if ans == a + b:
        print("Правильно!")
        correct += 1
    else:
        print("Ответ неверный.")
        errors += 1
        print(f"Осталось попыток: {3 - errors}")
print(f"Игра окончена. Правильных ответов: {correct}")
