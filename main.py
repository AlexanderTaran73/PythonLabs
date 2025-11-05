from utils.documents_app import get_owner_by_number, get_shelf_by_number


def main():
    print("Программа автоматизации для секретаря. Команды:")
    print(" p — узнать владельца документа")
    print(" s — узнать полку, где хранится документ")
    print(" q — выйти\n")

    while True:
        command = input("Введите команду: ").strip().lower()

        if command == 'q':
            print("Работа завершена.")
            break

        elif command == 'p':
            doc_number = input("Введите номер документа: ").strip()
            owner = get_owner_by_number(doc_number)
            print(f"Владелец документа: {owner}")

        elif command == 's':
            doc_number = input("Введите номер документа: ").strip()
            shelf = get_shelf_by_number(doc_number)
            if shelf == "документ не найден":
                print("Документ не найден.")
            else:
                print(f"Документ хранится на полке: {shelf}")

        else:
            print("Неизвестная команда. Попробуйте снова.\n")


if __name__ == "__main__":
    main()
