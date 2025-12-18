# fruits=['olma','banan','uzum','shaftoli']
# fruits.append('gilos')
# fruits.insert(11,'limon')
# new=['olma','hind bananssda']
# fruits+=new
# fruits.extend(['gilos','hind nok'])
# print(fruits)


# name=input('iltimos ismizngizni kiriting:')
# adress=input('iltimos manzilingizni kiriting:')
# age=input('iltimos yoshingizni kiriting:')
#
# new=[]
# new.extend([name,adress,age])
#
# print(new)

# del fruits[1:3]
# fruits.clear()
# fruits.remove('apple')



# odatlarim=['uxlash','pubg','chekish','noschia','kely','kitob oqish','insta']
# odatlarim.remove('kitob oqish')
# odatlarim.remove('pubg')
# odatlarim.remove('chekish')
# odatlarim.append('univergaborish')

# for in range(3)
# son=int(input('nechta mahsulot kerak :'))
# mahsulotlar=[]
# for s in range(son):
#     product=input(f"{s+1}-mahsulot nomi :")
#     mahsulotlar.append(product)
#
# print(mahsulotlar)




# odatlarim.extend(['yugurish','code','dars'])
# list
# name="bahouddin".strip()
# print(type(name))
# print(len(name))
# print(name.lower())
# print(name.count('x'))
# ism="behruz"
# # print(name[-2])
# ism+=name[-2]
# print(name)
# print(ism)
# print(name.replace('din','jon'))
# crud create,read,update,delete
# name='ali'
# adres='chorsu'
# age=22

# cars=['onix','gentra',33,'name','name']
# print(len(cars))
# print(cars)
# odatlarim 3 ta elementni ochirib 3 ta element qoshish
# 1 mavjud element o'zfartrishi kerak'

# print(type(cars))
# cars=list()
# print(type(cars))
# append insert extend +
# fruits=['olma','behi','uzum','shaftoli']
# fruits.remove(fruits[-2]) # remove element nomi bilan
# del fruits[1:3] # index bilan o'chirish
# fruits.clear() # elementlarni butunlay o'chirish
# new=fruits.pop(2)
# print(new)
# print(fruits)
# fruits[-2]=fruits[0]
# print(fruits)
# print(fruits[1:3:100])
# fruits.append('banan') # listni oxiriga 1 qoshadi
# fruits.append("nok")
# fruits.insert(11,'olcha')
# new=['gilos','hind banan']
# fruits+=new
# fruits.extend(['gilos','hind banansfw'])
# print(fruits)
# print(fruits[])

# user name,adres,age

#
# odatlarim=['uxlash','pupg','chekish','noschi','kley','kitob uqish','insta']
# new_hobbies=['python']

# name='ali'
# for nmas in odatlarim:
#     print(nmas)

# aralash=['salom',22,True,'nima']
# print(aralash)
# sonlar=[1,2,3,4,5,6,7]
# print(sonlar)
# sonlar=list(range(0,100,2))
# print(sonlar[1:])

#
# for i in range(3):
#     print(i)
# son=int(input("nechta mahsulot kerak:"))
# mahsulotlar=[]
# for s in range(son):
#     product=input(f"{s+1}-mahsulot nomi:")
#     mahsulotlar.append(product)
# print(mahsulotlar)



# 1. Listga Element Qo'shish:
# Listda yangi element qo'shing.
# Berilgan list: [1, 2, 3]
# 4 sonini list oxiriga qo'shing.
# Yangi list: [1, 2, 3, 4]
# 2. Listdan Elementni O'chirish:
# Berilgan listdan elementni o'chiring.
# Berilgan list: [5, 10, 15, 20]
# 15 sonini listdan o'chiring.
# Yangi list: [5, 10, 20]
# 3. List Elementini Yangilash:
# Listdagi biror elementni boshqa qiymat bilan yangilang.
# Berilgan list: [8, 9, 10]
# 2-pozitsiyadagi elementni 99 ga o'zgartiring.
# Yangi list: [8, 99, 10]
# 4. Listni Boshatish:
# Berilgan listdagi barcha elementlarni olib tashlang.
# Berilgan list: [1, 2, 3, 4, 5]
# Natija: []
# 5. Listga Bir Nechta Element Qo'shish:
# Listga bir nechta yangi element qo'shing.
# Berilgan list: [3, 6, 9]
# Oxiriga 12 va 15 sonlarini qo'shing.
# Yangi list: [3, 6, 9, 12, 15]
# 6. Listdan Elementni Indeks Bo'yicha O'chirish:
# Berilgan listdan indeks bo'yicha elementni o'chiring.
# Berilgan list: [7, 14, 21, 28, 35]
# 3-pozitsiyadagi elementni o'chiring.
# Yangi list: [7, 14, 21, 35]
# 7. Listga Element Qo'shish (Ma'lum Pozitsiyaga):
# Ma'lum bir indeksga yangi element qo'shing.
# Berilgan list: [2, 4, 6]
# 1-pozitsiyaga 3 ni qo'shing.
# Yangi list: [2, 3, 4, 6]
# 8. List Elementlarini Almashtirish:
# Listdagi bir qism elementlarni yangi qiymatlar bilan almashtiring.
# Berilgan list: [1, 2, 3, 4, 5]
# 2-4 indekslardagi elementlarni 7 va 8 ga almashtiring.
# Yangi list: [1, 7, 8, 5]
# 9. Listni Ko'chirish:
# Listdagi barcha elementlarni boshqa listga ko'chiring.
# Berilgan list: [11, 22, 33]
# Natija: [11, 22, 33]
# 10. Listning Oxirgi Elementini O'chirish:
# Listning oxirgi elementini olib tashlang.
# Berilgan list: [4, 5, 6]
# Yangi list: [4, 5]
# 11. Listni Uzunligini Topish:
# Listning nechta elementi borligini aniqlang.
# Berilgan list: [1, 2, 3, 4, 5]
# Natija: 5
# 12. Listni Birlashtirish:
# Ikkita listni birlashtirib, yangi list yarating.
# Berilgan listlar: [2, 4, 6] va [8, 10, 12]
# Yangi list: [2, 4, 6, 8, 10, 12]
# 13. Elementni Listdan Qidirish:
# Berilgan listda ma'lum bir element bor yoki yo'qligini tekshiring.
# Berilgan list: [5, 10, 15]
# Element 10 bor yoki yo'qligini tekshiring.
# Natija: True
# 14. Listda Nechta Marta Uchraganini Aniqlash:
# Berilgan listda biror element nechta marta uchraganligini toping.
# Berilgan list: [7, 7, 7, 3, 3]
# Element 7 nechta marta bor?
# Natija: 3 marta
# 15. Listni Nusxalash:
# Berilgan listdan yangi nusxa oling.
# Berilgan list: [10, 20, 30]
# Yangi list nusxasi: [10, 20, 30]
