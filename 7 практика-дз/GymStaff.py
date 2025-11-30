class GymStaff:

    def __init__(self, name, salary):
        self.__name = name
        self.__salary = salary

    def giveRaise(self, how):
        self.__salary += how

    def work(self):
        return f'Работает'
    
    def __repr__(self):
        return f'{self.__class__.__name__}(name={self._GymStaff__name}, salary={self._GymStaff__salary})'

    
class Trainer(GymStaff):
    
    def __init__(self, name, salary = 100):
        super().__init__(name, salary)

    def work(self):
        return f'Тренер проводит тренировку'
    
class FrontDesk(GymStaff):

    def __init__(self, name, salary = 30):
        super().__init__(name, salary)

    def work(self):
        return f'Выдал полотенце и ключи'
    
class TowelBot(FrontDesk):

    def __init__(self, name, salary = 40):
        super().__init__(name, salary)
    
    def work(self):
        return f'Выдал полтенце'
    


