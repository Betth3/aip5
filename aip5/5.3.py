while True:
    word = input("Введите слово (для остановки - 'стоп'): ")
    if word == "стоп":
        break
    if "ф" in word or "Ф" in word:
        print("Ого! Это редкое слово!")
    else:
        print("Эх, это не очень редкое слово...")
    
