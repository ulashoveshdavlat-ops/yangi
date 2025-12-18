# name=input("Ismingizni yozing:")
# data={
#
#  }
# while True:
#     name = input("Ismingizni yozing:").strip()
#     if name:
# data={}
# key=0
# while True:
#     user=input("yozing")
#     if user=='stop':
#         break
#     if user:
#         if user[0] in data:
#             key+=1
#             u=user[0]
#             u+=str(key)
#             data[u]=user
#         else:
#             data[user[0]]=user
#     else:
#         print("nega matn yozmading")
# print(data)

#
# import random
# belgi=['+','-','*','/']
#
#
# while True:
#     son1=random.randint(1,100)
#     son2 = random.randint(1, 100)
#     amal=random.choice(belgi)
#
#     if amal=='+':
#         javob=son1+son2
#     elif amal=='-':
#         javob=son1-son2
#     elif amal=='*':
#         javob=son1*son2
#     elif amal=='//':
#         javob=son1//son2
#
#
#     print(f"{son1}{amal}{son2}=?")
#     user_answer=int(input("Javobingizni yozing:"))
#     if user_answer=="stop":
#         break
#
#     if int(user_answer)==javob:
#         print(f"Javobingiz to'g'ri {user_answer}  {javob}")
#         print(f"{son1}{amal}{son2}={javob}")
#
#     else:
#         print(f"Javobingiz xato Javob:{javob}")
#
#
#
# import random
# belgi=['+','-','*','//']
# count=0
# togri=0
# notogri=0
# while True:
#     son1=random.randint(1,10)
#     son2=random.randint(1,10)
#     amal=random.choice(belgi)
#
#     if amal=='+':
#         javob=son1+son2
#     elif amal=='-':
#         javob=son1-son2
#     elif amal == '*':
#         javob = son1 *son2
#     elif amal == '//':
#         javob = son1 //son2
#
#     print(f"{son1}{amal}{son2}=?")
#     user_answer = input("Javobni yoz(s):")
#     if user_answer == 'stop':
#         break
#     if not user_answer.isdigit():
#         print("javobni son bilan yozing")
#         continue
#     count+=1
#     if int(user_answer)==javob:
#         togri+=1
#         print(f"Javobingiz tog'ri {user_answer}   {javob}")
#         print(f"{son1}{amal}{son2}={javob}")
#     else:
#         notogri+=1
#         print(f"Javobiz xato JAVOB:{javob}")
#     data = f"BARCA {togri}:REAL {notogri}"
#     print(data)
#     if count==6:
#         data=f"BARCA {togri}:REAL {notogri}"
#         print(data)
#         break




# def salom_ber(name):
#     print("Assalomu alaykum",name)

# salom_ber("ali")
# salom_ber("vali")
# salom_ber("jobir")