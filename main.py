from utils.lucky_ticket import is_lucky_ticket

def main():
    try:
        number = int(input("Введите шестизначный номер билета: "))
        if is_lucky_ticket(number):
            print("Счастливый билет")
        else:
            print("Несчастливый билет")
    except ValueError as e:
        print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()
