from Station_pr import Station
from Worker import Worker
from Bicycle import Bicycle
from Client import Client

class Rental:
    def __init__(self):
        self.__stations = {}
        self.__bikes = {}
        self.__worker = {}
        self.__clients = {}

    @property
    def stations(self):
        return self.__stations

    @stations.setter
    def stations(self, value):
        self.__stations = value

    @property
    def bikes(self):
        return self.__bikes

    @bikes.setter
    def bikes(self, value):
        self.__bikes = value

    @property
    def worker(self):
        return self.__worker

    @worker.setter
    def worker(self, value):
        self.__worker = value

    @property
    def clients(self):
        return self.__clients

    @clients.setter
    def clients(self, value):
        self.__clients = value

    def add_station(self, station: Station):
        self.__stations[station.id] = station

    def remove_station(self, station: Station):
        if station.id in self.__stations:
            del self.__stations[station.id]
    
    def get_stations(self):
        return self.__stations

    def add_worker(self, worker: Worker):
        self.__worker[worker.id] = worker

    def remove_worker(self, worker: Worker):
        if worker.id in self.__worker:
            del self.__worker[worker.id]

    def get_list_workers(self):
        return self.__worker
    
    def register_bike(self, bike: Bicycle, station_id: int):
        self.__bikes[bike.id] = bike
        self.__stations[station_id].add_bike(bike)

    def get_listbikes(self):
        return list(self.__bikes.values())   
    
    def register_client(self, client: Client):
        self.__clients[client.id] = client

    def rent(self, client_id, station_id, bike_id):
        client = self.__clients[client_id]
        station = self.__stations[station_id]
        bike = self.__bikes[bike_id]

        if client.active_bike is not None:
            return 'У вас уже есть арендованный велосипед'
        
        station.remove_bike(bike_id)
        bike.issue()
        client.start_rental(bike_id, station_id)

    def return_bike(self, client_id: int, station_id: int, km: float):
        client = self.__clients[client_id]
        bike_id = client.active_bike
        bike = self.__bikes[bike_id]

        bike.accept(station_id, km)
        self.__stations[station_id].add_bike(bike)
        client.return_bike(station_id, km)
