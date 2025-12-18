# yosh=int(input("yoshingizni kiriting:"))
# if yosh<13:
#     print("bolalar uchun film")
# elif yosh<18:
#     print("o'smirlar uchun film")
# else:
#     print("kattalar uchun film")

# a=33
# b=200
# if a>b:print("a katta b dan")
# print("a")if a>b else print("b")

# darslar=["english","tarix","matematika"]
# for x in darslar:
#     print(x)
#
# for x in "banana":
#     print(x)
# fruits=['apple','banana','orange']
# for x in fruits:
#     print(x)
#     if x=='banana':
#           break
# for x in fruits:
#     if x=='banana':
#         continue
#         print(x)

# fruits=['apple','banana','cherry']
# adj=['red','big','tasty']
# for x in adj:
#     for y in fruits:
#         print(x,y)
#
# i=1
# while i<6:
#     print(i)
#     if i==3:
#         break
#     i+=1
# i=0
# while i<6:
#     i+=1
#     if i==3:
#         continue
# print(i)
# import random
#
# son = random.randint(1, 100) # 41
# while True:
#     user_answer=int(input("1,100 taxmin qiling:(0):")) # 77
#     if user_answer==0:
#         break
#     if son>user_answer:
#         print("Siz o'ylagandan kattaroq")
#     elif son<user_answer:
#         print("Siz oylagandan kichikroq")
#     else:
#         print(f"Topdingiz {son}        sizni javobiz {user_answer}")
#         break

# import random
#
# son = random.randint(1, 100)
# while True:
#     user_answer=int(input("1,100 taxmin qiling:(0):"))
#     if user_answer==0:
#         break
#     if son>user_answer:
#         c=son-user_answer
#         print(f"{c} shuncha son qo'shing")
#     elif son<user_answer:
#         d=user_answer-son
#         print(f"{d} shuncha son ayiring")
#     else:
#         print(f"Topdingiz {son}      sizni javobiz {user_answer}")
#         break
import random
c=[]
d=[]
tomonlar=['left','center','right']
i=0
while i<5:
    varatar=random.choice(tomonlar) # left
    user_answer=input(f"Varataga teping {tomonlar}(stop):") # right
    if user_answer=='stop':
        break
    if not user_answer in tomonlar:
        print(f"Faqat {tomonlar}larga teping ")
        continue
    print(f"Varata {varatar} tomonga sakramoqda")
    print(f"Siz zarbangaiz {user_answer} tomonga tepdingiz")
    if user_answer==varatar:
        print("Negoal")
        d.append(1)
    else:
        print("Gaoal")
        c.append(1)

if len(c)==5:
    print("siz yutdingiz tabriklayman ")
else:
    print("siz yutqazdingiz")
