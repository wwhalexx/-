from Clothing import Clothing, Jacket, Shirt, Pants

jacket = Jacket('Изоляция', 'Джакет', 'GUCCI', 'Осень')
shirt = Shirt('Рубашка', 'ТВОЕ', 'Лето')
pants = Pants('Шорты', 'Nike', 'Лето')

wardrobe = [jacket, shirt, pants]

# for i in wardrobe:
#     print(i, i.wear())

# wardrobe.remove(jacket)
# print("После удаления куртки:")
# for i in wardrobe:
#     print(i, i.wear())

print(pants.__dict__)
