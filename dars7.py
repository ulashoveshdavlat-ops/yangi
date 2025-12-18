# phone_dict={
#     "brand":"apple",
#     "price":1200,
#     "chp":['ekran qirilgan','yumks yegan',"rangi tanimas daraja"],
#     'change':('batraya','ekran','kamera qum')
# }
# print(phone_dict['chp'][1][8:])

# shajara={
#     'bobo':{
#         'name':'ali',
#         'age':80,
#         'adres':'chorsu',
#         'farzan':['vali','sobir',{
#             'rus':'chp'
#         }]
#     }
# }
# print(shajara['bobo']['adres'])
# print(shajara)
# jami=[]
# jami.append(shajara)
# print(jami)
# print(shajara['bobo']['farzan'][2]['rus'])

# keys=["a","b","c"]
# new_dict=dict.fromkeys(keys,3)
# print(new_dict)

# my_dict={'a':1,'b':2}
# value=my_dict.setdefault("abs",3)
# print(my_dict)
# students = {
#     "student1": {
#         "name": "Ali",
#         "age": 20,
#         "subjects": ["Mathematics", "Physics", "Chemistry"]
#     },
#     "student2": {
#         "name": "Laylo",
#         "age": 22,
#         "subjects": ["Biology", "History", "Geography"]
#     },
#     "student3": {
#         "name": "Bekzod",
#         "age": 19,
#         "subjects": ["Computer Science", "Mathematics"]
#     }
# }
#
# dicts={
#     'Ali':4,
#     'Laylo':3,
#     'Bekzod':5
# }
# students['student1']['name']='Vali'
# name=input("Iltimos ismingizni kiriting:")
# if name:
#     age=int(input("yilingizni kiriting:"))
#     data=f"{name} siz {2025-age} yoshdaasiz"
#     print(data)
# else :
#     print("nega yozmading?")
# age=int(input("yoshingizni ayting:"))
# if age<13:
#     print("sizga 14000")
# elif age<18:
#     print("sizga 18000")
# else:
#     print("sizga 22000")
