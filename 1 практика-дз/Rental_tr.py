from Bicycle import Bicycle
from Station_pr import Station
from Client import Client
from Worker import Worker
from Rental import Rental

rental = Rental()

station1 = Station(1, "Центральная станция")
rental.add_station(station1)

bike1 = Bicycle(101, 0, 'YES')
bike2 = Bicycle(102, 15, 'YES')
rental.register_bike(bike1, 1)
rental.register_bike(bike2, 1)

client1 = Client(201)
rental.register_client(client1)

worker1 = Worker(301, "Иван", "Петров", "Сергеевич", "Механик", set())
worker1.add_station_worker(station1.id)
rental.add_worker(worker1)

print("Демонстрация работы класса Rental")
print("="*163)

print("Список станций:")
for st in rental.get_stations().values():
    print(f"ID: {st.id}, Название: {st.name}, Велосипедов: {len(st.bikes)}")

print("-"*163)
print("Список велосипедов в системе:")
for b in rental.get_listbikes():
    print(f"ID: {b.id}, Пробег: {b.mileage}, Статус: {b.status}, Station_id: {b.station_id}")

print("-"*163)
print("Список работников:")
for w in rental.get_list_workers().values():
    print(f"ID: {w.id}, {w.get_name_worker()}, Должность: {w.post}, Станции: {w.station}")

print("-"*163)
print("Клиент берёт велосипед 101 со станции 1")
print(rental.rent(201, 1, 101))
print(f"Активный велосипед клиента: {client1.active_bike}")
print("Список доступных велосипедов на станции 1:", [b.id for b in station1.list_bikes()])

print("-"*163)
print("Клиент возвращает велосипед 101 на станцию 1 (пробег 12 км)")
rental.return_bike(201, 1, 12)
print(f"Активный велосипед клиента: {client1.active_bike}")
print("История поездок клиента:", client1.get_travel_history())
print("Список доступных велосипедов на станции 1:", [b.id for b in station1.list_bikes()])
