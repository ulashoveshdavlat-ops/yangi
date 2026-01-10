# ombor={
#     "olma":{"price":5000,"quantity":10},
#     "banana":{"price":7000,"quantity":5},
#     "uzum":{"price":8000,"quantity":3},
# }
# def show_inventory():
#     print("Ombordagi mahsulotlar:")
#     for title, info in ombor.items():
#         print(f"{title} Narx: {info['price']} Soni:{info['quantity']}")
#
#
#
# def add_data():
#     title=input("Mahsulot nomi:").lower()
#     quantity=int(input("Nechta qo'shilsin:"))
#
#     if title in ombor:
#         ombor[title]["quantity"] += quantity
#         print("Mahsulot qo'shildi")
#     else:
#         print("Bunday mahsulot yo'q")
#
#
#
# def sell_product():
#     title=input("Sotiladigan  mahsulot :").lower()
#     quantity=int(input("Nechta sotildi:"))
#
#     if title not in ombor:
#       print("Bunday mahsulot yo'q")
#       return
#
#     if ombor[title]["quantity"]<quantity:
#         print("Omborda yetarli mahsulot yo'q")
#         return
#
#     ombor[title]["quantity"]-=quantity
#     print("Sotuv amalga oshdi")
#     if ombor[title]["quantity"]<=2:
#         print(f"Diqqat {title} kam qoldi , qo'shing")
#
# def start_project():
#   while True:
#     print("""
#     1- Omborni ko'rish
#     2- Mahsulor qo'shish
#     3- Sotuv qilish
#     4- Jami balance
#     5- Chiqish
#
#     """
#         )
#
#     choice=input("Tanlang:")
#     if choice=="1":
#         show_inventory()
#     elif choice=="2":
#         add_product()
#     elif choice=="3":
#         sell_product()
#
#     elif choice=="5":
#         break
#     else:
#         print("Noto'g'ri tanlov amalga oshdi")
#
# def jami_balance():


ombor = {
    "olma": {"price": 5000, "quantity": 10},
    "banan": {"price": 7000, "quantity": 5},
    "uzum": {"price": 8000, "quantity": 3}
}


# ombor['behi']={'price':4000,"quantity":7}
# print(ombor)

def add_new_product(title, price, quantity):
    ombor[title] = {'price': price, "quantity": quantity}
    print(f"{title} omborga qoshildi")


def show_inventory():
    print(" Ombordagi mahsulotlar:")
    for title, info in ombor.items():
        print(f"{title} | Narx: {info['price']} | Soni: {info['quantity']}")


def add_product():
    title = input("Mahsulot nomi: ").lower()
    quantity = int(input("Nechta qo‘shilsin: "))

    if title in ombor:
        ombor[title]["quantity"] += quantity
        print(" Mahsulot qo‘shildi")
    else:
        print("Bunday mahsulot omborda yo‘q")


def sell_product():
    title = input("Sotiladigan mahsulot: ").lower()
    quantity = int(input("Nechta sotildi: "))

    if title not in ombor:
        print(" Bunday mahsulot yo‘q")
        return

    if ombor[title]["quantity"] < quantity:
        print(" Omborda yetarli mahsulot yo‘q")
        return

    ombor[title]["quantity"] -= quantity
    print(" Sotuv amalga oshdi")

    if ombor[title]["quantity"] <= 2:
        print(f" Diqqat! {title} kam qoldi, qo‘shing!")


def get_total():
    total_sum = []
    for k, v in ombor.items():
        total = v['price'] * v['quantity']
        answer = f"{k} narx {v['price']} miqdor {v['quantity']} Jami:{total} so'm "
        print(answer)
        total_sum.append(total)

    return sum(total_sum)


def star_project():
    while True:
        print("""
    1 - Omborni ko‘rish
    2 - Mahsulot qo‘shish
    3 - Sotuv qilish
    4-  Jami balance 
    5-  Mahsulot qo'shish
    6 - Chiqish
    """)

        choice = input("Tanlang: ")

        if choice == "1":
            show_inventory()
        elif choice == "2":
            add_product()
        elif choice == "3":
            show_inventory()
            sell_product()
        elif choice == "4":
            print(get_total())
        elif choice == "5":
            show_inventory()
            title = input("mahsulot nomi")
            price = int(input(f"{title} narxi"))
            quantity = int(input(f"{title} miqdori"))
            add_new_product(title, price, quantity)
        elif choice == "6":
            print("Dastur tugadi")
            break
        else:
            print(" Noto‘g‘ri tanlov")

# star_project()

