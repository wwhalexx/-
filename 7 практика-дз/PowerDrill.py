class Tool:

    def __init__(self, name, brand, weight, material):
        self.__name = name
        self.__brand = brand
        self.__weight = weight
        self.__material = material

    def ToolInfo(self):
        return f'Название: {self.__name}, брэнд: {self.__brand}, вес: {self.__weight}, материал: {self.__material}'
    
class PowerDrill(Tool):

    def __init__(self, name, brand, weight, material, voltage):
        super().__init__(name, brand, weight, material)
        self.__voltage = voltage

    def ToolInfo(self):
        return f'{super().ToolInfo()}, напряжение: {self.__voltage}'
    



