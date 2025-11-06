from utils.date_parser import parse_date

def main():
    print("Введите дату или 'q' для выхода.\n")

    while True:
        user_input = input("Дата: ").strip()
        if user_input.lower() == "q":
            break

        try:
            result = parse_date(user_input)
            if result:
                print(f"Дата в формате datetime: {result}\n")
            else:
                raise ValueError("Формат даты не распознан.")
        except Exception as e:
            print(e)


if __name__ == "__main__":
    main()