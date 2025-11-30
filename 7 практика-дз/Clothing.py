class Clothing:

    def __init__(self, name, brand, season):
        self.__name = name
        self.__brand = brand
        self.__season = season

    def wear(self):
        return f'Носится'
    
    def __str__(self):
        return f'Название: {self.__name}, бренд: {self.__brand}, сезон: {self.__season}'
    
class Jacket(Clothing):

    def __init__(self, insulation, name, brand, season):
        super().__init__(name, brand, season)
        self.__insulation = insulation

    def wear(self):
        return f'Согревает'
    
class Shirt(Clothing):
    
    def __init__(self, name, brand, season):
        super().__init__(name, brand, season)

    def wear(self):
        return 'Одевается'
    
class Pants(Clothing):

    def __init__(self, name, brand, season):
        super().__init__(name, brand, season)

    def wear(self):
        return f'Надеваются'
    
 