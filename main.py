from leap_year import is_leap_year

def main():
    try:
        year = int(input("Введите год: "))
        if is_leap_year(year):
            print("Високосный год")
        else:
            print("Обычный год")
    except ValueError:
        print("Ошибка: введите корректное число")

if __name__ == "__main__":
    main()
