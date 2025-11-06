from datetime import datetime

def parse_date(date_str: str):
    formats = [
        "%A, %B %d, %Y",
        "%A, %d.%m.%y",
        "%A, %d %B %Y"
    ]

    for fmt in formats:
        try:
            return datetime.strptime(date_str, fmt)
        except ValueError:
            continue

    return None
