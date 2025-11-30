class Game:
    def __init__(self, title, genre, price, playtime, difficulty, rating):
        self.__title = title
        self.__genre = genre
        self.__price = price
        self.__playtime = playtime
        self.__difficulty = difficulty
        self.__rating = rating

    @property
    def title(self):
        return self.__title

    @property
    def genre(self):
        return self.__genre

    @property
    def price(self):
        return self.__price

    @property
    def playtime(self):
        return self.__playtime

    @property
    def difficulty(self):
        return self.__difficulty

    @difficulty.setter
    def difficulty(self, value):
        self.__difficulty = float(value)

    @property
    def rating(self):
        return self.__rating

    @rating.setter
    def rating(self, value):
        self.__rating = float(value)

    def summary(self):
        return (f'Игра: {self.__title}, жанр: {self.__genre}, цена: {self.__price}, длительность: {self.__playtime}, сложность: {self.__difficulty}, рейтинг: {self.__rating}')

    def platform(self):
        return 'Платформа'

    def audience(self):
        return 'Целевая аудитория'

    def calculate(self):
        return (self.__rating + self.__difficulty) / 2


class RPG(Game):
    def __init__(self, title, price, playtime):
        super().__init__(title, "RPG", price, playtime, difficulty=0, rating=0)

    def platform(self):
        return f'{super().platform()}: PC'

    def audience(self):
        return f'{super().audience()}: Подростки и взрослые'

    def calculate(self):
        self.difficulty = self.playtime / 10
        return self.difficulty


class Puzzle(Game):
    def __init__(self, title, price, playtime):
        super().__init__(title, "Puzzle", price, playtime, difficulty=0, rating=0)

    def platform(self):
        return f'{super().platform()}: Мобильные устройства'

    def audience(self):
        return f'{super().audience()}: Все возрасты'

    def calculate(self):
        self.difficulty = self.playtime / 10
        self.rating = 10 - self.difficulty / 2
        return self.rating