wallet = {
    "Ulashov Eshdavlat": {'card': 9860140121995512, 'cash': 50000}
}

data = {
    'Mehmonov Azamjon': {'card': 9860140121893246, 'cash': 700000},
    'Akbaraliyev Diyorbek': {'card': 9860140125693246, 'cash': 90000},
    'Barakayev Nurbek': {'card': 9860140121897777, 'cash': 50000},
}

comunal = {
    'electr': {'raqami': 1262345, 'cash': 20000},
    'uyali telefon ': {'raqami': 6121265, 'cash': 15000},
    'gaz': {'raqami': 43434356, 'cash': 12000}
}


def show_wallet():
    for title, info in wallet.items():
        print(f"{title} | Karta raqami: {info['card']} | Balans: {info['cash']}")


def show_data():
    for title, info in data.items():
        print(f"{title} | Karta raqami: {info['card']} | Balans: {info['cash']}")

    choice = int(input("Karta raqamini kiriting :"))
    otkazma = None
    for title, info in data.items():
        if choice == info['card']:
            otkazma = title
            break
    if otkazma:

        show_wallet()
        print("O'tkazma summasini kiriting:")
        summa = int(input("Summani yozing:"))
        if summa > wallet['Ulashov Eshdavlat']['cash']:
            print("Balansingiz yetarli emas !!")
        else:
            wallet['Ulashov Eshdavlat']['cash'] -= summa
            data[otkazma]['cash'] += summa
            print(f"Sizning hisobingizdan {summa} so'm {otkazma} kartasiga o'tkazildi")
    else:
        print("Bunday karta raqami topilmadi!")


def show_comunal():
    for title, info in comunal.items():
        print(f"{title} | Hisob raqami: {info['raqami']} | Balans: {info['cash']}")

    choice = int(input("Hisob  raqamini kiriting :"))
    otkazma = None
    for title, info in comunal.items():
        if choice == info['raqami']:
            otkazma = title
            break
    if otkazma:

        show_wallet()
        print("O'tkazma summasini kiriting:")
        summa = int(input("Summani yozing:"))
        if summa > wallet['Ulashov Eshdavlat']['cash']:
            print("Balansingiz yetarli emas !!")
        else:
            wallet['Ulashov Eshdavlat']['cash'] -= summa
            comunal[otkazma]['cash'] += summa
            print(f"Sizning hisobingizdan {summa} so'm {otkazma} hisob raqamiga  o'tkazildi")
    else:
        print("Bunday hisob raqami topilmadi!")


def tranzaksiya():
    print("""
    1- Hisobingizni tekshirish
    2- Kartalarga o'tkazish 
    3- Kommunal to'lovlar
    4- Chiqish
    
    
    
    
    """)
    while True:
        choice = input("Tanlang:")
        if choice == "1":
            show_wallet()
        elif choice == "2":
            show_data()
        elif choice == "3":
            show_comunal()
        else:
            break


tranzaksiya()
