# 1) 1 dan 10 gacha sondagi faqat juftlarini chiqarish
#
# Vazifa:
# while yordamida 1 dan 10 gacha sonlarni aylaning.
# Agar son juft bo‘lsa — ekranga chiqaring.
#
# Talab:
#
# while
#
# if (juftlikni tekshirish x % 2 == 0)

# import random

# i=int(input("1;10 oralig'ida son tanlang:"))
#
# while i<=10:
#     if i%2==0:
#         print("bu juft son ")
#         break
#     else :
#         print("bu toq son ")
#         break
#
#



# 2) 1 dan n gacha bo‘lgan sonlar yig‘indisini hisoblash
#
# Vazifa:
# Foydalanuvchi n kiritadi.
# 1 → n gacha bo‘lgan sonlar yig‘indisini toping.
#
# Talab:
#
# while
# i=1
# s=0
# n=int(input("Sonni kiriting:"))
# while i<=n:
#     s+=i
#     i+=1
#     print(s)
#     if n>=0:
#       print("manfiy sonlarda ishlamaydi")

# if shart hohlasang qo‘llang (masalan, faqat musbat sonlarda ishlash)
#
# 3) Foydalanuvchi to‘xtatmaguncha son kiritadi
#
# Vazifa:
# Foydalanuvchidan son so‘rang.
# U 0 kiritmaguncha davom eting.
# Oxirida nechta son kiritganini ayting.
#
# Talab:
#
# while (infinite)
#
# if (0 bo‘lsa to‘xtash)

# n=int(input("sonni kiriitng:"))
# s=[]
# while n>0:
#     s.append(+1)
#     if n==0:
#         print("yakunlandi:")
#         break
# print(f"siz {len(s)} martta son kirgizdingiz ")


# s = []
#
# while True:
#     n = int(input("Son kiriting (to‘xtash uchun 0): "))
#     if n == 0:
#         print("Yakunlandi")
#         break
#     s.append(n)
#
# print(f"Siz {len(s)} marta son kiritdingiz")

# 4) Foydalanuvchi kiritgan raqamni teskari chiqarish
#
# Vazifa:
# Masalan: 1234 → 4321
#
# Talab:
#
# while n > 0
#
# raqam ajratish: n % 10
#
# if orqali tekshirish (masalan, manfiy son bo‘lsa xabar berish)
#
# n = int(input("Sonni kiriting:"))
# teskari=0
# while n>0:
#     raqam=n%10
#     teskari=teskari*10+raqam
#     n//=10
#
#     print("teskari",teskari)
#     break
# if n<=0:
#     print("Adashdingiz amaliyot yakunlandi")


#
# 5) Foydalanuvchi parol kiritadi — 3 ta imkoniyat
#
# Vazifa:
# To‘g‘ri parol "12345" bo‘lsin.
# Foydalanuvchi 3 marotaba noto‘g‘ri kiritsa — bloklanadi.
#
# Talab:
#
# while attempts < 3
#
# if/elif/else
#
# password=12345
# attemps=0
# while attemps<3:
#     m=int(input("5 xonali parolni kiriting:"))
#     if m==password:
#         print("Kirish to'g'ri ")
#         break
#     elif m!=password:
#         attemps+=1
#         print("Kirish xato")
#     else:
#         print("xatolik yuz berdi")
# if attemps==3:
#     print("Siz bloklandingiz")
#
#
#


# 6) 1 dan 20 gacha faqat 3 ga bo‘linadigan sonlarni chiqarish
#
# Vazifa:
# Har bir sonni tekshirib:
# 3 ga bo‘linadigan bo‘lsa — chiqarish, bo‘lmasa chiqarmaslik.
#
# Talab:
#
# while
#
# if (bo‘linish sharti)
#
# else (hech narsa qilma yoki “o‘tmadi” deb yozish mumkin)
# n=int(input("1dan 20 gacha son tanlang:"))
# s=[]
# while 0<n<=20:
#
#     if n%3==0:
#         s.append(1)
#         print(f"Son uchga bo'linadi ")
#         break
#     else:
#         print("xato")
# else:
#     print("xato")