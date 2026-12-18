users = {
    "vlasuk_nazar": ("pass123", [10, 8, 3, 11, 6, 2, 9, 7, 4, 12]),
    "maks_protasl": ("qwerty45", [11, 9, 8, 7, 10, 6, 12, 8]),
    "artem_malik": ("mypass99", [4, 2, 6, 3, 5, 1, 7, 4, 3]),
    "svitlana_lisovetska": ("sofia2026", [9, 5, 4, 8, 10, 3, 7, 11, 2]),
}

login = input("Логін: ").strip()
password = input("Пароль: ")

if login in users and users[login][0] == password:
    grades = users[login][1]
    good = 0
    bad = 0
    for g in grades:
        if 5 <= g <= 12:
            good += 1
        elif 1 <= g <= 4:
            bad += 1
    print("Оцінки:", grades)
    print("Від 5 до 12:", good)
    print("Від 1 до 4:", bad)
else:
    print("Невірний логін або пароль")
