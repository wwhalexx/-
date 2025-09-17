class Worker:
    def __init__(self, id: int, name: str, surname: str, otch: str, post: str, station: set):
        self.__id = id
        self.__name = name
        self.__surname = surname
        self.__otch = otch
        self.__post = post
        self.__station = station

    @property
    def id(self):
        return self.__id

    @id.setter
    def id(self, value):
        self.__id = value

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        self.__name = value

    @property
    def surname(self):
        return self.__surname

    @surname.setter
    def surname(self, value):
        self.__surname = value

    @property
    def otch(self):
        return self.__otch

    @otch.setter
    def otch(self, value):
        self.__otch = value

    @property
    def post(self):
        return self.__post

    @post.setter
    def post(self, value):
        self.__post = value

    @property
    def station(self):
        return self.__station

    @station.setter
    def station(self, value):
        self.__station = value

    def add_station_worker(self, id_station):
        self.__station.add(id_station)

    def remove_station_worker(self, id_station):
        self.__station.discard(id_station)

    def get_name_worker(self):
        return f'Работник {self.__surname} {self.__name} {self.__otch}'.strip()