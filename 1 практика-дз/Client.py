class Client:

    def __init__(self, id):
        self.__id = id
        self.__active_bike = None
        self.__history_travel = []

    @property
    def id(self):
        return self.__id

    @property
    def active_bike(self):
        return self.__active_bike

    @active_bike.setter
    def active_bike(self, value):
        self.__active_bike = value

    @property
    def history_travel(self):
        return self.__history_travel
    
    def start_rental(self, bike_id, station_from):
        if self.__active_bike is not None:
            return f'Невозможно взять велосипед, так как вы уже взяли велосипед {self.__active_bike}'
        self.__active_bike = bike_id
        self.__history_travel.append({
            'bike_id': bike_id,
            'station_from': station_from, 
            'station_to': None,
            'km': None
        })

    def return_bike(self, station_to, km):
        if self.__active_bike is None:
            return 'Вы не имеете активных поездок'
        last_rental = self.__history_travel[-1]
        last_rental['station_to'] = station_to
        last_rental['km'] = km
        self.__active_bike = None

    def get_travel_history(self):
        return self.__history_travel
