from utils.dating_service import make_pairs

def main():
    boys_input = input("Введите имена мальчиков через запятую: ").strip()
    girls_input = input("Введите имена девочек через запятую: ").strip()

    boys = [b.strip() for b in boys_input.split(",") if b.strip()]
    girls = [g.strip() for g in girls_input.split(",") if g.strip()]

    result = make_pairs(boys, girls)

    if isinstance(result, str):
        print(result)
    else:
        print("Идеальные пары:")
        for boy, girl in result:
            print(f"{boy} и {girl}")

if __name__ == "__main__":
    main()
