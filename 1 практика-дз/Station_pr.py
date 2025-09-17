from Bicycle import Bicycle

class Station:
    def __init__(self, id, name):
        self.__id = id
        self.__name = name
        self.__bikes = {}

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, new_id):
        self.__id = new_id

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, new_name):
        self.__name = new_name

    @property
    def bikes(self):
        return self.__bikes

    @bikes.setter
    def bikes(self, bikes_dict):
        self.__bikes = bikes_dict

    def add_bike(self, bike: Bicycle):
        self.__bikes[bike.id] = bike
        bike.station_id = self.__id
        bike.status = 'YES'

    def remove_bike(self, bike_id: int):
        if bike_id in self.__bikes:
            return self.__bikes.pop(bike_id)
        return 'Велосипед не найден на станции'
    
    def list_bikes(self):
        return [b for b in self.__bikes.values() if b.status == 'YES']
