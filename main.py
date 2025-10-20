from utils.middle_char import get_middle_char

def main():
    word = input("Введите слово из латинских букв: ").strip()
    if not word.isalpha():
        print("Ошибка: введите корректное слово из букв")
        return
    result = get_middle_char(word)
    print(f"Результат: {result}")

if __name__ == "__main__":
    main()
