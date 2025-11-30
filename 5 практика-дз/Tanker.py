import random

class Tanker:

    NumList: list[str] = ['Танкер_1', 'Танкер_2', 'Танкер_3', 'Танкер_4', 'Танкер_5', 'Танкер_6', 'Танкер_7', 'Танкер_8', 'Танкер_9', 'Танкер_10', 'Танкер_11', 'Танкер_12', 'Танкер_13', 'Танкер_14']
    MasList: list[str] = ['Вода', 'Молоко', 'Топливо', 'Химикаты']

    def __init__(self) -> None:
        self.tanker_name = random.choice(Tanker.NumList)
        self.liquid_type = random.choice(Tanker.MasList)

    def __str__(self) -> str:
        return f"{self.tanker_name} — {self.liquid_type}"

class TankerConvoy:

    def __init__(self):
        self.train: list[Tanker] = [Tanker() for _ in range(56)]

    def shuffle(self):
        random.shuffle(self.train)

    def get(self, i: int) -> Tanker:
        return self.train[i]