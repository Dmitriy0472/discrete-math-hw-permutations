from math import factorial

def findIndexByWord(word,summ):
    if len(word) == 0 :
        return summ
    else:
        alphabet = sorted(list(set(word)))
        len_word = len(word)
        summ += alphabet.index(word[0]) * factorial(len_word - 1)
        return (findIndexByWord(word[1:], summ))


def findWordByIndex(index_word,alphabet):
    if len(alphabet) == 0:
        return ""
    else:
        len_alphabet = len(alphabet)
        size_block = factorial(len_alphabet - 1)
        index_char = index_word // size_block
        index_word = index_word % size_block
        char = alphabet[index_char]
        alphabet.remove(alphabet[index_char])
        return char + findWordByIndex(index_word, alphabet)


def validate_input(value, check_type, alphabet=None):
    if check_type == "choice":
        try:
            choice = int(value)
        except ValueError as error:
            raise ValueError("Пункт меню должен быть числом 0, 1 или 2") from error
        if choice not in (0, 1, 2):
            raise ValueError("Выберите пункт меню 0, 1 или 2")
        return choice
    if check_type == "alphabet":
        if not value:
            raise ValueError("Алфавит не должен быть пустым")
        if len(set(value)) != len(value):
            raise ValueError("В алфавите не должно быть повторяющихся букв")
        if any(char not in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" for char in value):
            raise ValueError("Алфавит должен содержать только заглавные английские буквы A-Z")
        return sorted(value)
    if check_type == "word":
        if any(char not in alphabet for char in value):
            raise ValueError("Слово содержит буквы, которых нет в алфавите")
        if len(value) != len(alphabet):
            raise ValueError("Слово должно содержать столько же букв, сколько алфавит")
        if set(value) != set(alphabet):
            raise ValueError("Каждая буква алфавита должна встречаться в слове ровно один раз")
        return value
    if check_type == "index":
        try:
            index = int(value)
        except ValueError as error:
            raise ValueError("Индекс должен быть целым числом") from error
        if index < 0:
            raise ValueError("Индекс не может быть отрицательным")
        max_index = factorial(len(alphabet)) - 1
        if index > max_index:
            raise ValueError(f"Индекс слишком велик. Максимально допустимый индекс: {max_index}")
        return index
    raise ValueError("Неизвестный тип проверки")


while True:
    print("Введите 1, чтобы найти индекс по слову, 2 - чтобы найти слово по индексу, или 0 для выхода")
    try:
        choice = validate_input(input("Введите пункт меню: "), "choice")
    except ValueError as error:
        print(error)
        continue
    if choice == 0:
        break

    try:
        alphabet = validate_input(input("Введите алфавит: "), "alphabet")
    except ValueError as error:
        print(error)
        continue
    if choice == 1:
        word = input("Введите слово: ")
        try:
            validate_input(word, "word", alphabet)
        except ValueError as error:
            print(error)
            continue
        print(findIndexByWord(word, 0))
    elif choice == 2:
        try:
            index = validate_input(input("Введите индекс: "), "index", alphabet)
        except ValueError as error:
            print(error)
            continue
        print(findWordByIndex(index, alphabet))