# 1. Sonni juft yoki toqligini aniqlash
# Masala: Foydalanuvchidan biror butun son (int) kiritishni so‘rang va uning juft yoki toqligini aniqlang.
# Kirish: 15
# Chiqish: Bu son toq.

# son=input("sonni kiriting:")
#
# if int(son)%2==0:
#     print("bu son juft:")
# else:
#     print("bu son toq:")


# 2. Haroratni tahlil qilish
# Masala: Foydalanuvchidan haroratni float shaklida kiritishni so‘rang. Agar harorat 0 dan past bo‘lsa, "Havo sovuq", 0 va 20 oralig‘ida bo‘lsa "Havo salqin", 20 dan yuqori bo‘lsa "Havo issiq" deb chiqaring.
# Kirish: 18.5
# Chiqish: Havo salqin.

# H=float(input("Haroratni kiriting:"))
# if H<0:
#     print("Havo sovuq")
# elif 0<H<20:
#     print("Havo salqin")
# else:
#     print("Havo issiq")



# 3. To‘rtburchak shaklidagi xonani maydonini hisoblash
# Masala: Xonaning uzunligi va kengligini float sifatida qabul qilib, maydonini hisoblang va chiqaring.
# Kirish: Uzunlik = 5.5, Kenglik = 4.2
# Chiqish: Xonaning maydoni: 23.1 kv.m.

# a=float(input("Maydonni bo'yini kiriting:"))
# b=float(input("Maydonni enini kiriting:"))
# c=a*b
# print("Maydonni yuzasi",c,"m2")




# 4. Ism uzunligini aniqlash
# Masala: Foydalanuvchidan ismini so‘rang va agar ism uzunligi 5 dan kam bo‘lsa "Ismingiz juda qisqa", 5 dan 8 gacha bo‘lsa "Ismingiz o‘rtacha uzunlikda", 8 dan uzun bo‘lsa "Ismingiz juda uzun" deb chiqaring.
#
# Kirish: Sardor
# Chiqish: Ismingiz o‘rtacha uzunlikda.
# name=len(input("Iltimos ismingizni kiriting:"))
# if name<5:
#     print("ismingiz juda qisqa")
# elif 5<name<8:
#     print("ismingiz o'rtacha uzunlikda")
# else:
#     print("ismingiz juda uzun")
#


# 5. Baholash tizimi
# Masala: Foydalanuvchidan ballini (int) kiritishni so‘rang va quyidagi shartlarga asosan baho qo‘ying:
#
# 90 va undan yuqori – A
# 80-89 – B
# 70-79 – C
# 60-69 – D
# 60 dan past – F
# Kirish: 85
# Chiqish: Sizning bahoyingiz: B

# score=int(input("Iltimos balingizni kiriting:"))
# if int(score)<60:
#     print("Sizning bahongiz F ")
# elif 60<int(score)<69:
#     print("Sizning bahongiz D ")
# elif 70<int(score)<79:
#     print("Sizning bahongiz C ")
# elif 80<int(score)<89:
#     print("Sizning bahongiz B ")
# else:
#     print("Sizning bahongiz A ")


# 6. Yil faslini aniqlash
# Masala: Foydalanuvchidan oy tartib raqamini (int, 1-12 oralig‘ida) kiritishni so‘rang va faslni aniqlang:
#
# 12, 1, 2 – Qish
# 3, 4, 5 – Bahor
# 6, 7, 8 – Yoz
# 9, 10, 11 – Kuz
# Kirish: 3
# Chiqish: Bahor fasli.

#
# fasl=int(input("Sonni kiriting(1-12):"))
# if fasl ==1:
#     print("qish fasli")
# elif fasl==2:
#     print("qish fasli")
# elif fasl==3:
#     print("bahor fasli")
# elif fasl==4:
#     print("bahor fasli")
# elif fasl==5:
#     print("bahor fasli")
# elif fasl==6:
#     print("yoz fasli")
# elif fasl==7:
#     print("yoz fasli")
# elif fasl==8:
#     print("yoz fasli")
# elif fasl==9:
#     print("kuz fasli")
# elif fasl==10:
#     print("kuz fasli")
# elif fasl==11:
#     print("kuz fasli")
# elif fasl==12:
#     print("qish fasli")
# else:
#     print("Xato")




