def is_leap_year(year: int) -> bool:
    if year < 1582:
        return year % 4 == 0
    else:
        return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
