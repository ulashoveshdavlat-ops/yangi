# phone={
#     'brand':'apple',
#     'model':'iphone16',
#     'price':1300,
#     'health':90,
#     'xitoy':False,
#     'brand':'samsung'
#
#
# }
# print(phone)
# car={
#     'brand':'chevrolet',
#     'model':'lacetti',
#     'price':4500
# }
#

son=int(input("nechta mahsulot kerak:"))
products=[]
for i in range(son):
    product=input(f'{i+1}-nomi:')
    if product in products:
        print(f"{product}borku aytildi")
    else:
        products.append(product)

jami=[]

karzinka={
    'non':4200,
    'cola':13000,
    'nos':5000,
    'choy':10000,
    'banan':22000,
    'gosht':130000,

}
for mahsulot in products:
    if mahsulot  in karzinka:
       answer=f'bizda {mahsulot}bor narxi{karzinka[mahsulot]}som'
       jami.append(karzinka[mahsulot])
       print(answer)
    else:
        asnwer=f'bizda qolmabdi'
        print(asnwer)
print(f'jami:{sum(jami)}som')







# del car['brand']
# del car
# new=car.pop('price')
# boshqa=car.popitem()
# print(car)
# print(new)
# print(boshqa)
# print(car.get('models','bunda lugat yoq'))
# print(car['price'])
# car['color']='red'
# car['model']='gm'
# car.update({'models':'onix'})
# data=car['price']
# print(data)
# print(car)
# print(type(car.keys()))
# print(type(car.values()))
# new=list(car.values())
# old=list(car.keys())
# item_new=list(car.items())
# print(new)
# print(old)
# print(item_new)


