# 1. Listga Element Qo'shish:
# Listda yangi element qo'shing.
# Berilgan list: [1, 2, 3]
# 4 sonini list oxiriga qo'shing.
# Yangi list: [1, 2, 3, 4]
# new=[1,2,3,4,5]
# new.append(6)
# print(new)
from dataclasses import replace

# 2. Listdan Elementni O'chirish:
# Berilgan listdan elementni o'chiring.
# Berilgan list: [5, 10, 15, 20]
# 15 sonini listdan o'chiring.
# new=[5,10,15,20]
# new.remove(new[2])
# print(new)

# 3. List Elementini Yangilash:
# Listdagi biror elementni boshqa qiymat bilan yangilang.
# Berilgan list: [8, 9, 10]
# 2-pozitsiyadagi elementni 99 ga o'zgartiring.
# Yangi list: [8, 99, 10]
# new=[8,9,10]
# new[1]=99
# print(new)

# 4. Listni Boshatish:
# Berilgan listdagi barcha elementlarni olib tashlang.
# Berilgan list: [1, 2, 3, 4, 5]
# Natija: []
# new=[1,2,3,4,5,6,7,8,9]
# new.clear()
# print(new)

# 5. Listga Bir Nechta Element Qo'shish:
# Listga bir nechta yangi element qo'shing.
# Berilgan list: [3, 6, 9]
# Oxiriga 12 va 15 sonlarini qo'shing.
# Yangi list: [3, 6, 9, 12, 15]

# new=[3,6,9,12,15]
# new.append(17)
# new.append(19)
# print(new)

# 6. Listdan Elementni Indeks Bo'yicha O'chirish:
# Berilgan listdan indeks bo'yicha elementni o'chiring.
# Berilgan list: [7, 14, 21, 28, 35]
# 3-pozitsiyadagi elementni o'chiring.
# Yangi list: [7, 14, 21, 35]

# new=[7,14,21,28,35]
# new.remove(new[3])
# print(new)

# 7. Listga Element Qo'shish (Ma'lum Pozitsiyaga):
# Ma'lum bir indeksga yangi element qo'shing.
# Berilgan list: [2, 4, 6]
# 1-pozitsiyaga 3 ni qo'shing.
# Yangi list: [2, 3, 4, 6]

# new=[2,4,6]
# new.insert(1,3)
# print(new)

# 8. List Elementlarini Almashtirish:
# Listdagi bir qism elementlarni yangi qiymatlar bilan almashtiring.
# Berilgan list: [1, 2, 3, 4, 5]
# 2-4 indekslardagi elementlarni 7 va 8 ga almashtiring.
# Yangi list: [1, 7, 8, 5]

# new=[1,2,3,4,5]
#
# new[2]=7
# new[3]=8
#
# print(new)

# 9. Listni Ko'chirish:
# Listdagi barcha elementlarni boshqa listga ko'chiring.
# Berilgan list: [11, 22, 33]
# Natija: [11, 22, 33]
# new=[11,22,33]
# numbers=new
# print(numbers)


# 10. Listning Oxirgi Elementini O'chirish:
# Listning oxirgi elementini olib tashlang.
# Berilgan list: [4, 5, 6]
# Yangi list: [4, 5]

# new=[4,5,6]
# new.remove(new[2])
# print(new)

# 11. Listni Uzunligini Topish:
# Listning nechta elementi borligini aniqlang.
# Berilgan list: [1, 2, 3, 4, 5]

# new=[1,2,3,4,5]
#
# print(len(new))

# 12. Listni Birlashtirish:
# Ikkita listni birlashtirib, yangi list yarating.
# Berilgan listlar: [2, 4, 6] va [8, 10, 12]
# Yangi list: [2, 4, 6, 8, 10, 12]
# new=[2,4,6]
# num=[8,10,12]
# c=new+num
# print(c)


# 13. Elementni Listdan Qidirish:
# Berilgan listda ma'lum bir element bor yoki yo'qligini tekshiring.
# Berilgan list: [5, 10, 15]
# Element 10 bor yoki yo'qligini tekshiring.
# Natija: True
# new=[5,10,15]
# for n in new:
#     if n ==10:
#
#         print("true")

# 14. Listda Nechta Marta Uchraganini Aniqlash:
# Berilgan listda biror element nechta marta uchraganligini toping.
# Berilgan list: [7, 7, 7, 3, 3]
# Element 7 nechta marta bor?
# Natija: 3 marta

# new=[7,7,7,3,3]
# print(new.count(7))

# 15. Listni Nusxalash:
# Berilgan listdan yangi nusxa oling.
# Berilgan list: [10, 20, 30]
# Yangi list nusxasi: [10, 20, 30]

# new=[10,20,30]
# newn=[]
# newn.extend(new)
# print(newn)





