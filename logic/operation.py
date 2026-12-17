import tabulate

def catalog(data):
    while True:
        menu = [
            ["1", "Концерти"],
            ["2", "Виставки"],
            ["3", "Театр"],
            ["0", "Назад"]
        ]

        print("\n" + tabulate.tabulate(
            menu,
            headers=["КАТЕГОРІЇ ПОДІЙ"],
            tablefmt="fancy_grid"
        ))

        choice = input("Ваш вибір: ")

        if choice == "1":
            show_events(data, "Концерт")

        elif choice == "2":
            show_events(data, "Виставка")

        elif choice == "3":
            show_events(data, "Театр")

        elif choice == "0":
            break

        else:
            print("Невірний вибір!")

def show_events(data, category):
    events = []

    for event in data:
        if event["category"] == category:
            events.append(event)

    while True:
        print("\n>", category.upper(), "<")

        if len(events) == 0:
            print("Подій поки немає!")
            break

        table = []

        for event in events:
            table.append([
                event["id"],
                event["title"],
                event["venue"],
                event["date"],
                event["time"],
                event["free_tickets"],
                str(event["price_uah"]) + " ₴"
            ])

        print(tabulate.tabulate(
            table,
            headers=["ID", "Назва події", "Місце", "Дата",
                     "Час", "Вільні квитки", "Ціна"],
            tablefmt="fancy_grid"
        ))

        print("\n          <==Введіть ID події, щоб переглянути її==>")
        print("                    <===0.НАЗАД===>")

        choice = input("                       ВАШ ВИБІР: ")

        if choice == "0":
            break

        found = False

        for event in events:
            if str(event["id"]) == choice:
                info = [
                    ["Назва", event["title"]],
                    ["Категорія", event["category"]],
                    ["Місце проведення", event["venue"]],
                    ["Дата", event["date"]],
                    ["Час", event["time"]],
                    ["Вільні квитки", event["free_tickets"]],
                    ["Ціна квитка", str(event["price_uah"]) + " ₴"]
                ]

                print("\n" + tabulate.tabulate(
                    info,
                    headers=["Характеристика", "Інформація Про Подію"],
                    tablefmt="fancy_grid"
                ))

                found = True
                input("\nНатисніть Enter, щоб повернутися до списку подій...")
                break

        if not found:
            print("Подію з таким ID не знайдено!")