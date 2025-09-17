class TemperatureConverter:

    def __init__(self, temp_cel):
        self.__celsius = temp_cel

    def to_fahrenheit(self):
        return round(self.__celsius*9/5 + 32, 2)

    def to_kelvin(self):
        return round(self.__celsius + 273.15, 2)

for i in range(10):
    celsius = float(input('Введите температру в градусах цельсия: '))
    converter = TemperatureConverter(celsius)
    fahrenheit = converter.to_fahrenheit()
    kelvin = converter.to_kelvin()
    print(f"Температура в Фаренгейтах: {fahrenheit}")
    print(f"Температура в Кельвинах: {kelvin}")