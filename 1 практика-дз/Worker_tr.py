from Worker import Worker

worker1 = Worker(1, "Иван", "Петров", "Сергеевич", "Механик", set())

print("Демонстрация работы класса Worker")
print("-" * 163)

print("Атрибуты работника:")
print(f"ID: {worker1.id}")
print(f"Имя: {worker1.name}")
print(f"Фамилия: {worker1.surname}")
print(f"Отчество: {worker1.otch}")
print(f"Должность: {worker1.post}")
print(f"Станции: {worker1.station}")

print("-" * 163)
print("Добавляем станции работнику")
worker1.add_station_worker(1)
worker1.add_station_worker(2)
print(f"Станции после добавления: {worker1.station}")

print("-" * 163)
print("Удаляем станцию с ID=1")
worker1.remove_station_worker(1)
print(f"Станции после удаления: {worker1.station}")

print("-" * 163)
print("Выводим ФИО работника:")
print(worker1.get_name_worker())
