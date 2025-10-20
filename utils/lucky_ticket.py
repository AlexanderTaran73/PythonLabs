def is_lucky_ticket(number: int) -> bool:
    number_str = str(number)

    if len(number_str) != 6:
        raise ValueError("Номер билета должен быть шестизначным числом")

    first_half = sum(int(digit) for digit in number_str[:3])
    second_half = sum(int(digit) for digit in number_str[3:])

    return first_half == second_half
