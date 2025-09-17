from Bicycle import Bicycle

bike1 = Bicycle(1, 0, 'YES')
bike2 = Bicycle(2, 30, 'NO', 2)

print('Демонстрация работы атрибутов bike2')
print(f'ID: {bike2.id}')
print(f'Пробег: {bike2.mileage}')
print(f'Статус: {bike2.status}')
print(f'Station_id: {bike2.station_id}')

print('-'*163)
print('Демонстрация работы атрибутов bike1')
print(f'ID: {bike1.id}')
print(f'Пробег: {bike1.mileage}')
print(f'Статус: {bike1.status}')
print(f'Station_id: {bike1.station_id}')

print('-'*163)
print('Демонстрация работы методов и свойств bike1')
bike1.issue()
print(f'Статус: (после метода "взять в аренду"): {bike1.status}')
print(f'Пробег: {bike1.get_mileage()}')

print('-'*163)
print('Демонстрация работы методов и свойств bike1')
bike1.accept(2, 20)
print(f'Статус (после метода "возврат"): {bike1.status}')
print(f'Station_id (после метода "возврат"): {bike1.station_id}')
print(f'Пробег после поездки: {bike1.get_mileage()}')

