from DatabasePool import DatabasePool

dbs = [DatabasePool(f"DB{i}") for i in range (4)]
try:
    db5 = DatabasePool ("DB5")
except RuntimeError as e:
    print ("Ошибка:", e)
del dbs [0]
db5 = DatabasePool ("DB5" )
print ("Сноздана база: ", db5.name )