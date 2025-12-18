# 1. List (Ro'yxatlar) bo'yicha masalalar:
# 1-masala:
# Kirish: Foydalanuvchidan 5 ta son kiritishni so‘rang va ularni listga joylang.
# Chiqish: Shu listdagi eng katta va eng kichik sonni ekranga chiqaring.

# a=input("5ta sonni kiriting:")
# b=input("sonni kiriting:")
# c=input("sonni kiriting:")
# d=input("sonni kiriting:")
# e=input("sonni kiriting:")
#
#
# new=[a,b,c,d,e]
# print(max(new))
# print(min(new))

# 2-masala:
# Kirish: Berilgan listdagi barcha elementlarni 2 ga ko‘paytiring.
# Chiqish: Yangi hosil bo‘lgan listni ekranga chiqaring.

# a=2*(int(input("sonni kiriting:")))
# new=[]
# new.append(a)
# print(new)

# 3-masala:
# Kirish: Berilgan listdan takrorlangan elementlarni olib tashlang.
# Chiqish: Unikal elementlardan iborat yangi listni ekranga chiqaring.

# a=[1,1,1,2,3,4,5,6,6]
# a=set(a)
# print(a)
# 4-masala:
# Kirish: Foydalanuvchidan 7 ta so‘z kiritishini so‘rang.
# Chiqish: So‘zlarni alifbo tartibida ekranga chiqaring.

# a=input("birinchi so'zni kiriting:").strip()
# b=input("ikkinchi so'zni kiriting:").strip()
# c=input("uchunchi so'zni kiriting:").strip()
# d=input("to'rtinchi so'zni kiriting:").strip()
# e=input("beshinchi so'zni kiriting:").strip()
# f=input("oltinchi so'zni kiriting:").strip()
# g=input("yettinchi so'zni kiriting:").strip()
#
# new=[a,b,c,d,e,f,g]
# print(sorted(new))


# 5-masala:
# Kirish: List berilgan. Listdagi barcha toq sonlarni o‘chirib tashlang.
# Chiqish: Faqat juft sonlardan iborat listni ekranga chiqaring.

# new=[1,2,3,4,5,6,7,8,9]
# new2=[]
# for i in new:
#     if i%2==0:
#         new2.append(i)
#
# print(new2)

# 6-masala:
# Kirish: List ichida boshqa listlar berilgan, har bir ichki listning eng katta elementini toping.
# Chiqish: Har bir ichki listning eng katta elementlaridan iborat yangi listni ekranga chiqaring.

# new=[[11,22],[55,12],[19,21],[22,44]]
# a=[]
# for i in new:
#     print(i)
#     if max(i):
#         a.append(i)
#
# print(a)


# 2. Dictionary (Lug‘atlar) bo‘yicha masalalar:
# 1-masala:
# Kirish: Foydalanuvchidan ism va yoshini so‘rab, ularni dictionaryga saqlang.
# Chiqish: Dictionaryni ekranga chiqaring.
# age=int(input('yoshingizni kiriitng:'))
# ism=input("ismingizni kiriting:")
# a={
#     'age':age,
#     'ism':ism
# }
#
# print(a)



#
# 2-masala:
# Kirish: Dictionaryda o‘quvchilar va ularning baholari bor. Har bir o‘quvchining o‘rtacha bahosini hisoblang.
# Chiqish: O‘quvchi ismi va uning o‘rtacha bahosini ekranga chiqaring.
# name=input("ismingizni kiriting:")
# a={
#     'name':name,
#     'bahomath':97,
#     'bahoeng':88,
#     'bahogeo':77,
#
# }
# new=[]
# for i in a :
#     new.append(i)
# b=int(sum(new)/3)
# print(b)

# 3-masala:
# Kirish: Dictionary berilgan. Agar dictionaryda "age" kaliti bo‘lsa, uning qiymatini 1 taga oshiring.
# Chiqish: Yangilangan dictionaryni ekranga chiqaring.
# data={
#     'age':20,
#     'shahar':'toshkent',
#     'ism':'aziz'
# }
# if 'age' in data:
#     data['age']+=1
#
# print(data)



#
# 4-masala:
# Kirish: Berilgan dictionarydan barcha kalitlarni alifbo tartibida chiqaring.
# Chiqish: Kalitlar ro‘yxatini ekranga chiqaring.
# data={
#     'age':20,
#     'shahar':'toshkent',
#     'ism':'aziz'
# }
# print(sorted(data.keys()))

#
# 5-masala:
# Kirish: Dictionary berilgan. Faqat "salary" qiymati 500 dan katta bo‘lgan xodimlarni ekranga chiqaring.
# Chiqish: Mos keluvchi xodimlar ro‘yxatini ekranga chiqaring.
# data={
#     'salary':500,
#     'name':'ali'}
# 1. Mehmonxonadagi Xonalar Bandi
# Mehmonxonada 5 ta xona bor. Har bir xonaning band yoki bo‘sh ekanligini lug‘at (dict) ko‘rinishida saqlang.
#
# Foydalanuvchi mehmon kelganida unga bo‘sh xonani berish kerak.
# Agar mehmonxona to‘lsa, yangi mehmon uchun joy yo‘qligini bildiring.
# Foydalanuvchi hohlasa, bo‘sh xonalar ro‘yxatini ko‘rsin.
# xonalar = {
#     101: "band",
#     102: "bo'sh",
#     103: "band",
#     104: "bo'sh",
#     105: "band"
# }
# a=int(input("xonani raqamini kiriting:"))
#
# if xonalar.values=="bo'sh":
#         print("Bu xona bo'sh kirishingiz mumkin")
# else:
#         print("Bu xonaga mehmon joylashgan ")
#

# 2. Savdo do‘koni - Mahsulotlarni boshqarish
# Do‘konda sotilayotgan mahsulotlar mavjud. Ularning nomi va narxi lug‘at (dict) shaklida saqlanadi.
#
# Foydalanuvchi mahsulot qo‘shishi, narxini o‘zgartirishi yoki uni o‘chirishi mumkin.
# Agar mahsulot do‘konda bo‘lmasa, unga xabar beriladi.
# Do‘kondagi barcha mahsulotlar ro‘yxatini chiqarish mumkin.
# dokon = {
#     "olma": 12_000,
#     "banan": 18_000,
#     "shaftoli": 22_000,
#     "uzum": 15_000
# }



# 3. Sport musobaqasi – Ishtirokchilar ballari
# Sport musobaqasida ishtirokchilar to‘plagan ballari bilan lug‘at (dict) shaklida saqlanadi.
#
# Har bir ishtirokchiga ball qo‘shish mumkin.
# Eng yuqori ball to‘plagan ishtirokchini topish kerak.
# Foydalanuvchi musobaqadan chiqishi mumkin
# ballar = {
#     "Ali": 85,
#     "Bobur": 90,
#     "Sarvar": 78,
#     "Zarina": 92
# }
# 4. Kitoblar katalogi – To‘plam (set) bilan ishlash
# Kutubxona katalogi kitoblarni to‘plam (set) sifatida saqlaydi.
#
# Foydalanuvchi yangi kitob qo‘shishi mumkin.
# Katalogdagi barcha kitoblarni chiqarish kerak.
# Har bir kitob faqat bir marta kiritilishi kerak.
# kutubxona = {
#     "Python Dasturlash",
#     "Sun’iy Intellekt Asoslari",
#     "Ma’lumotlar Bazasini Boshqarish",
#     "Algoritmlar va Ma’lumotlar Tuzilmalari"
# }
# 5. Avtobus chiptalari – Ro‘yxatlar (list) bilan ishlash
# Avtobusda 10 ta joy bor. Har bir yo‘lovchi joy band qilish uchun navbat bilan ro‘yxatga kiritiladi.
#
# Har bir band qilingan joyni ro‘yxat (list) sifatida saqlang.
# Foydalanuvchi chipta sotib olsa, unga bo‘sh joy beriladi.
# Agar barcha joylar band bo‘lsa, unga xabar beriladi.
# Foydalanuvchi hohlasa, hali bo‘sh joylar ro‘yxatini ko‘rsin.
# joylar = [1, 3, 5, 7, 9]


