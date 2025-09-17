class Bicycle:
    def __init__(self, id: int, mileage: float = 0.0, status: str = 'YES', station_id: int | None = None):
        self.__id = id
        self.__mileage = mileage
        self.__status = status
        self.__station_id = station_id

    @property
    def id(self):
        return self.__id

    @property
    def mileage(self):
        return self.__mileage

    @mileage.setter
    def mileage(self, value: float):
        self.__mileage = value

    @property
    def status(self):
        return self.__status

    @status.setter
    def status(self, value: str):
        self.__status = value

    @property
    def station_id(self):
        return self.__station_id

    @station_id.setter
    def station_id(self, value: int | None):
        self.__station_id = value

    def issue(self):
        if self.status != 'YES':
            return 'Нельзя арендовать этот велосипед'
        self.status = 'NO'
        self.station_id = None

    def accept(self, to_station_id: int, delta_km: float):
        if self.status != 'NO':
            return 'Велосипед нельзся вернуть, так как вы его не брали'
        self.station_id = to_station_id
        self.mileage += delta_km
        self.status = 'YES'

    def get_mileage(self):
        return self.mileage
