class Musician:
    def __init__(self, name, instrument, experience):
        self.__name = name
        self.__instrument = instrument
        self.__experience = experience

    def practice(self, years):
        self.__experience += years

    def get_instrument_initial(self):
        return self.__instrument[0]
    def __repr__(self):
        return (f'Название: {self.__name}, инструмент: {self.__instrument}, опыт: {self.__experience}')


class Soloist(Musician):
    def __init__(self, name, instrument, experience):
        super().__init__(name, instrument, experience)

    def practice(self, years):
        super().practice(years + 1)


