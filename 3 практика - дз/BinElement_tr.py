from BinElement import IndexTree
import random

it = IndexTree()
for i in range(24):
    it.insert_key(random.randint(4, 44))

print("Поиск элементов:")
print(it.search_key(17))  # Найден узел (объект BinElement или None)
print(it.search_key(57))  # None
print(it.search_key(37))  # Найден узел или None