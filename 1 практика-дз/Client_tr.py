from Client import Client

client1 = Client(101)

print('Демонстрация работы атрибутов client1')
print(f'ID: {client1.id}')
print(f'Активный велосипед: {client1.active_bike}')
print(f'История поездок: {client1.history_travel}')

print('-'*163)
print('Демонстрация работы метода start_rental')
client1.start_rental(1, "Station A")
print(f'Активный велосипед: {client1.active_bike}')
print(f'История поездок: {client1.history_travel}')

print('-'*163)
print('Попытка взять ещё один велосипед')
client1.start_rental(2, "Station B")
print(f'Активный велосипед: {client1.active_bike}')
print(f'История поездок: {client1.history_travel}')

print('-'*163)
print('Демонстрация работы метода return_bike')
client1.return_bike("Station C", 15)
print(f'Активный велосипед: {client1.active_bike}')
print(f'История поездок: {client1.history_travel}')
