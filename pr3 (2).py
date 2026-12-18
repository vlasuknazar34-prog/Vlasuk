catalog = [
    {"code": "A01", "name": "Клавіатура", "price": 1450.50, "stock": 8},
    {"code": "A02", "name": "Миша", "price": 85.00, "stock": 15},
    {"code": "A03", "name": "Килимок", "price": 320.25, "stock": 20},
]
cart = {}
fmt = lambda p: f"{p:06.2f}грн" if p < 100 else f"{p:.2f}грн"

while True:
    print("\n1-Каталог | 2-Додати | 3-Видалити | 4-Купити | 5-Адмін | 0-Вихід")
    cmd = input("Дія: ").strip()

    if cmd == "1":
        for item in catalog:
            print(item["code"], item["name"], fmt(item["price"]), "залишок:", item["stock"])

    elif cmd == "2":
        code = input("Код товару: ").strip().upper()
        qty = int(input("Кількість: "))
        found = False
        for item in catalog:
            if item["code"] == code:
                found = True
                if qty > 0 and cart.get(code, 0) + qty <= item["stock"]:
                    cart[code] = cart.get(code, 0) + qty
                    print("Додано в кошик")
                else:
                    print("Недостатньо на складі")
        if not found:
            print("Товар не знайдено")

    elif cmd == "3":
        code = input("Код товару для видалення: ").strip().upper()
        if code in cart:
            del cart[code]
            print("Видалено")
        else:
            print("Немає в кошику")

    elif cmd == "4":
        if not cart:
            print("Кошик порожній")
        else:
            total = 0.0
            for code, qty in cart.items():
                for item in catalog:
                    if item["code"] == code:
                        s = round(item["price"] * qty, 2)
                        total = round(total + s, 2)
                        item["stock"] -= qty
                        print(item["name"], "x", qty, "=", fmt(s))
            print("Разом:", fmt(total))
            cart.clear()

    elif cmd == "5":
        if input("Пароль адміна: ").strip() == "admin":
            for item in sorted(catalog, key=lambda x: x["stock"]):
                print(item["name"], "-> залишок:", item["stock"])
        else:
            print("Невірний пароль")

    elif cmd == "0":
        break