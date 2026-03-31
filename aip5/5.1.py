n = int(input("Сколько слов вы хотите ввести: "))
result = ""
for i in range(n):
    word = input("Введите слово: ")
    if result == "":
        result = word
    elif word == "" or word == " ":
        print("Вы должны ввести слово")
        word = input("Снова введите слово: ")
        result = result + " " + word
    else:
        result = result + " " + word
print("Результат:", result)
