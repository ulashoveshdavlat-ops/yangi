# 1. Takroriy sonlarni olib tashlash
# Masala: Berilgan ro‘yxatda takroriy elementlar mavjud. Faqat unikal (bir martalik) elementlardan iborat ro‘yxatni qaytaring.
nums = [1, 2, 3, 2, 4, 1, 5]
# # Natija: [1, 2, 3, 4, 5]
# nums=set(nums)
# print(nums)




# ✅ 2. Ikkita ro‘yxat orasidagi umumiy elementlar
# Masala: Ikkita ro‘yxat berilgan. Ular orasidagi umumiy elementlarni toping.
# a = [1, 2, 3, 4]
# b = [3, 4, 5, 6]
# a=set(a)
# b=set(b)
# print(a.intersection(b))


# ✅ 3. Faqat birinchi ro‘yxatda bor elementlar
# Masala: Ikkita ro‘yxat berilgan. Faqat birinchi ro‘yxatda bor, lekin ikkinchisida yo‘q elementlarni toping.
# a = [1, 2, 3, 4]
# b = [3, 4, 5, 6]
# # # Natija: {1, 2}
#
# a=set(a)
# b=set(b)
# print(a.difference(b))


# ✅ 4. To‘plamda nechta element borligini aniqlang
# Masala: Berilgan ro‘yxatni to‘plamga aylantirib, undagi elementlar sonini aniqlang.
# data = [1, 2, 2, 3, 4, 4, 5]
# # Natija: 5
# data=set(data)
# print(len(data))


# ✅ 5. Foydalanuvchi kiritgan so‘zlar orasidan yagona so‘zlar sonini aniqlash
# Masala: Foydalanuvchi n ta so‘z kiritadi. Ular orasida nechtasi unikal ekanligini aniqlang.
# # Kirish:
# # 5
# # apple
# # banana
# # apple
# # orange
# # banana
# # Chiqish: 3
# a=input("So'zni kiriting:")
# a=set(a)
# print(len(a))


# ✅ 6. Matndan unikal harflarni ajratib oling
# Masala: Berilgan matndan barcha unikal harflarni set yordamida ajratib oling (faqat harflarni).
# text = "hello world"
# # Natija: {'h', 'e', 'l', 'o', 'w', 'r', 'd'}
# text=set(text)
# print(text)
