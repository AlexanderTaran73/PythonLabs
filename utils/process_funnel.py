import csv


def load_purchases(filepath: str) -> dict:
    purchases = {}
    with open(filepath, encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)

        for user_id, category in reader:
            purchases[user_id] = category

    return purchases


def build_funnel(visit_log_path: str, purchases: dict, output_path: str) -> None:
    with open(visit_log_path, encoding="utf-8") as visit, \
         open(output_path, "w", encoding="utf-8", newline="") as out:

        reader = csv.reader(visit)
        writer = csv.writer(out)

        writer.writerow(["user_id", "source", "category"])

        next(reader)

        for user_id, source in reader:
            category = purchases.get(user_id)
            if category:
                writer.writerow([user_id, source, category])
