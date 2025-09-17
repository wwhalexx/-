from Bicycle import Bicycle
from Station_pr import Station

bike1 = Bicycle(1, 10, 'YES')
bike2 = Bicycle(2, 25, 'NO')
bike3 = Bicycle(3, 0, 'YES')

station1 = Station(101, "Центральная станция")

print("Демонстрация работы класса Station")

print("Добавляем велосипеды на станцию")
station1.add_bike(bike1)
station1.add_bike(bike2)
station1.add_bike(bike3)

print(f"Список доступных велосипедов на станции '{station1.name}':")
for b in station1.list_bikes():
    print(f"ID: {b.id}, Пробег: {b.mileage}, Статус: {b.status}, Station_id: {b.station_id}")

print("-" * 163)
print("Удаляем велосипед с ID=1")
removed = station1.remove_bike(1)
print("Удалён:", removed)

print(f"Список доступных велосипедов на станции '{station1.name}' после удаления:")
for b in station1.list_bikes():
    print(f"ID: {b.id}, Пробег: {b.mileage}, Статус: {b.status}, Station_id: {b.station_id}")
