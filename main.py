from utils.process_funnel import load_purchases, build_funnel


def main():
    purchases_file = "purchases.csv"
    visit_log_file = "visit_log.csv"
    output_file = "funnel.csv"

    print("Загрузка данных о покупках...")
    purchases = load_purchases(purchases_file)

    print("Обработка visit_log.csv...")
    build_funnel(visit_log_file, purchases, output_file)

    print("Готово! Создан файл:", output_file)


if __name__ == "__main__":
    main()
