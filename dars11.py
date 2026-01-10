# def get_data(x,*args,z=10,y=5):
#     print(*args,x,y)
# get_data(30,12,23,45,)

# def aralash (name,age):
#     if name=="ali":
#         name+='jon'
#     return name
#
# new=aralash('ali',22)
# print(new.upper)
# data=aralash('vali',44)
# print(data)

# def tanishuv(ism, sharif):
#     print(f"Assalomu alaykum. Mening ismim {ism} {sharif}")
#
#
# tanishuv(sharif="valiyev", ism="ali")
# tanishuv(sharif="jo’rayev", ism="islom")

# def yigindi(a, b, c):
#     print(a, "+", b, "+", c, "=", a + b + c)
#
#
# yigindi(3, c=1, b=2)

# def get_product(*args,**kwargs):
#     return kwargs
#     # new=get_product(**kwargs)
#     # print(new)
#
# son=get_product(2,3,4,4,54,5,olma='qizil',nok='sariq',banan='hindi')
# print(son.items())

# def counting_salary(name,part,**kwargs):
#     standard=30
#     jami=sum(list(kwargs.values()))
#     c=(jami*standard)*0.11
#     full=(jami*standard)-c
#     data=f"{name.title()} haftalik {full} $ "
#     return data
#
# data=counting_salary("nurulloh",'barber',monday=8,th=8,w=8,thr=8,fr=8,st=8)
# print(f"Uyga {data} pul jo'natadi")

#
# def funk(a,b=10,*args,c=20,**kwargs):
#     print(f"a:{a},b:{b},args:{args},kwargs:{kwargs}")
# funk(1,2,3,4,c=30,d=40,e=50)
# def funksiya(a, b, c=10, *args, d, e=20, **kwargs):
#     print(f"a = {a}")
#     print(f"b = {b}")
#     print(f"c = {c}")
#     print(f"args = {args}")
#     print(f"d = {d}")
#     print(f"e = {e}")
#     print(f"kwargs = {kwargs}")

#
# cars=['onix','matiz','tico']
# for i,v in enumerate(cars,start=100):
#     print(i,v)



# age=int(input("yoshingiz:"))
# jinsi=input("jinsingiz:")
#
# if all([age>18,jinsi.lower()=="erkak"]):
#     print("ol")
# elif any([age>18,jinsi.lower()=='ayol']):
#     print("voy sharmanda")
# else:
#     print("yoqol")

#
# def sigaret_cell(age, jinsi):
#     if all([age > 18, jinsi.lower() == 'erkak']):
#         print("ol")
#     elif any([age > 18, jinsi.lower() == 'ayol']):
#         print("sharmanda")
#     else:
#         print('yoqol')
#
#
# while True:
#
#     age = int(input("yoshingiz:"))
#     if age == 0:
#         break
#     jinsi = input("jinsingiz")
#     sigaret_cell(age, jinsi)
#
#
#
# warehouse=[
#     {'id':1,'title':'olma','scale':'kg','price':15000,'quantity':20},
#     {'id': 2, 'title': 'anor', 'scale': 'kg', 'price': 17000, 'quantity': 27},
#     {'id': 3, 'title': 'uzum', 'scale': 'kg', 'price': 22000, 'quantity': 24},
#     {'id': 4, 'title': 'nok', 'scale': 'kg', 'price': 25000, 'quantity': 17},
#     {'id': 5, 'title': 'shaftoli', 'scale': 'kg', 'price': 30000, 'quantity': 23},
#     {'id': 5, 'title': 'limon', 'scale': 'kg', 'price': 19000, 'quantity': 15},
#     {'id': 6, 'title': 'a nanas', 'scale': 'dona', 'price': 35000, 'quantity': 100},
#
# ]
#

#
# warehouse=[
#     {'id': 1, 'title': 'ananas', 'scale': 'dona', 'price': 18000, 'quantity': 20},
#     {'id': 2, 'title': 'banan', 'scale': 'kg', 'price': 18000, 'quantity': 15},
#     {'id': 3, 'title': 'kartoshka', 'scale': 'kg', 'price': 4000, 'quantity': 100},
#     {'id': 4, 'title': 'piyoz', 'scale': 'kg', 'price': 3500, 'quantity': 80},
#     {'id': 5, 'title': 'sabzi', 'scale': 'kg', 'price': 3000, 'quantity': 60},
#     {'id': 6, 'title': 'shakar', 'scale': 'kg', 'price': 11000, 'quantity': 40},
#     {'id': 7, 'title': 'guruch', 'scale': 'kg', 'price': 13000, 'quantity': 50},
# ]
#
#
# def get_info():
#     for p in warehouse:
#         answer=f"ID={p['id']} nomi {p['title']} qoldiq {p['quantity']} {p['scale']}"
#         print(answer)
# get_info()

#
# warehouse=[
#     {'id': 1, 'title': 'ananas', 'scale': 'dona', 'price': 18000, 'quantity': 20},
#     {'id': 2, 'title': 'banan', 'scale': 'kg', 'price': 18000, 'quantity': 15},
#     {'id': 3, 'title': 'kartoshka', 'scale': 'kg', 'price': 4000, 'quantity': 100},
#     {'id': 4, 'title': 'piyoz', 'scale': 'kg', 'price': 3500, 'quantity': 80},
#     {'id': 5, 'title': 'sabzi', 'scale': 'kg', 'price': 3000, 'quantity': 60},
#     {'id': 6, 'title': 'shakar', 'scale': 'kg', 'price': 11000, 'quantity': 40},
#     {'id': 7, 'title': 'guruch', 'scale': 'kg', 'price': 13000, 'quantity': 50},
# ]
#
#
# def get_info():
#     for p in warehouse:
#         answer=f"ID={p['id']} nomi {p['title']} qoldiq {p['quantity']} {p['scale']}"
#         print(answer)
# get_info()
# def cell_product(id,product_count):
#     pr=None
#     for mahsulot in warehouse:
#         if mahsulot['id']==id:
#             pr=mahsulot
#
#     if pr:
#         if id==pr['id'] and product_count<pr['quantity']:
#             print("oldingiz")
#         elif id == pr['id'] and product_count >pr['quantity']:
#             print(f"{pr['title']} dan {pr['quantity']} qolgan xolos")
#     else:
#         print(f"{id}li mahsulotimizdan qolmagan")
#
#
# cell_product(22,22)
#
#
# def start_cell():
#     while True:
#         get_info()
#         id=int(input("ID sini yozing:"))
#         if id==0:
#             break
#         count=int(input("Qancha olasiz:"))
#         cell_product(id,count)
#
# start_cell()


#
#
# warehouse=[
#     {'id': 1, 'title': 'ananas', 'scale': 'dona', 'price': 18000, 'quantity': 20},
#     {'id': 2, 'title': 'banan', 'scale': 'kg', 'price': 18000, 'quantity': 15},
#     {'id': 3, 'title': 'kartoshka', 'scale': 'kg', 'price': 4000, 'quantity': 100},
#     {'id': 4, 'title': 'piyoz', 'scale': 'kg', 'price': 3500, 'quantity': 80},
#     {'id': 5, 'title': 'sabzi', 'scale': 'kg', 'price': 3000, 'quantity': 60},
#     {'id': 6, 'title': 'shakar', 'scale': 'kg', 'price': 11000, 'quantity': 40},
#     {'id': 7, 'title': 'guruch', 'scale': 'kg', 'price': 13000, 'quantity': 50},
# ]
#
#
#
# # get_info()
# def cell_product(id,product_count):
#     pr=None
#     for mahsulot in warehouse:
#         if mahsulot['id']==id:
#             pr=mahsulot
#
#     if pr:
#         if id==pr['id'] and product_count<pr['quantity']:
#             print("oldingiz")
#             data=[]
#             for update in warehouse:
#                 if pr['id']==update['id']:
#                     update['quantity']=update['quantity']-product_count
#                     print(update)
#                     data.append(update)
#                 else:
#                     data.append(update)
#             print(data)
#
#         elif id == pr['id'] and product_count >pr['quantity']:
#             print(f"{pr['title']} dan {pr['quantity']} qolgan xolos")
#     else:
#         print(f"{id}li mahsulotimizdan qolmagan")
#
#
# # cell_product(22,22)
# def get_info():
#     for p in warehouse:
#         answer=f"ID={p['id']} nomi {p['title']} qoldiq {p['quantity']} {p['scale']}"
#         print(answer)
# def start_cell():
#     get_info()
#     while True:
#         id=int(input("Id sini yozing:"))
#         if id==0:
#             break
#         count=int(input("Qancha olasiz:"))
#         cell_product(id,count)
#         get_info()
#
# start_cell()
#
#
# sotib olgandan keyin jami somma
# agar 100 mingdan oshsa 1 foiz

ombor = {
    "olma": {"price": 5000, "quantity": 10},
    "banan": {"price": 7000, "quantity": 5},
    "uzum": {"price": 8000, "quantity": 3}
}


# ombor['behi']={'price':4000,"quantity":7}
# print(ombor)

def add_new_product(title,price,quantity):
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
    4- Jami balance 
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
            add_new_product(title,price,quantity)
        elif choice == "6":
            print("Dastur tugadi")
            break
        else:
            print(" Noto‘g‘ri tanlov")

star_project()














