result = ""
while True:
    word = input("Введите слово (для остановки - 'стоп'): ")
    if word == "стоп":
        break
    if result == "":
        result = word
    elif word == "" or word == " ":
        print("Вы должны ввести слово")
        word = input("Снова введите слово: ")
        result = result + " " + word
    else:
        result = result + " " + word
print("Результат:", result)
