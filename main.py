from utils.customer import Customer

def detect_delimiter(header_line):
    if "\t" in header_line:
        return "\t"
    return ","


def read_csv_with_header(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = [ln.rstrip("\n") for ln in f if ln.strip() != ""]

    if not lines:
        return [], []

    delimiter = detect_delimiter(lines[0])
    header = [h.strip() for h in lines[0].split(delimiter)]

    rows = []
    for ln in lines[1:]:
        parts = [p.strip() for p in ln.split(delimiter)]
        if len(parts) < len(header):
            parts += [""] * (len(header) - len(parts))
        rows.append(parts)

    return header, rows


def build_customers_from_rows(header, rows):
    idx = {name: i for i, name in enumerate(header)}

    required_cols = ["name", "device_type", "browser", "sex", "age", "bill", "region"]
    idx_lower = {k.lower(): v for k, v in idx.items()}

    for col in required_cols:
        if col not in idx_lower:
            raise ValueError(f"В файле отсутствует колонка: '{col}'")

    customers = []
    for row in rows:
        get = lambda col: row[idx_lower[col]] if idx_lower[col] < len(row) else ""
        cust = Customer(
            full_name=get("name"),
            device_type=get("device_type"),
            browser=get("browser"),
            sex=get("sex"),
            age=get("age"),
            bill=get("bill"),
            region=get("region"),
        )
        customers.append(cust)
    return customers


def save_descriptions_to_txt(path, descriptions):
    with open(path, "w", encoding="utf-8") as f:
        for desc in descriptions:
            f.write(desc + "\n")


def main():
    source = "web_clients_correct.csv"
    target = "result.txt"

    header, rows = read_csv_with_header(source)
    if not header:
        print("Файл пустой или не найден")
        return

    customers = build_customers_from_rows(header, rows)
    descriptions = [c.to_description() for c in customers]
    save_descriptions_to_txt(target, descriptions)
    print("Описания сохранены в", target)


if __name__ == "__main__":
    main()
