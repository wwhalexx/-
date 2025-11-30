from accessify import private, protected 

class ScooterA:
    def __init__(self, speed, distance, max_speed, passengers, capacity,
                 empty_seats, seats_occupied, fuel_tank, fuel,
                 engine_oil_capacity, engine_oil, luggage_spaces, luggage):
        self.__speed = 0
        self.__distance = 0
        self.__max_speed = max_speed
        self.__passengers = []
        self.__capacity = capacity
        self.__empty_seats = 0
        self.__seats_occupied = 0
        self.__fuel_tank = fuel_tank
        self.__fuel = 0.0
        self.__engine_oil_capacity = engine_oil_capacity
        self.__engine_oil = 0.0
        self.__luggage_spaces = luggage_spaces
        self.__luggage = []

        self.set_speed(speed)
        self.set_distance(distance)
        self.set_passengers(passengers)
        self.set_empty_seats(empty_seats)
        self.set_seats_occupied(seats_occupied)
        self.set_fuel(fuel)
        self.set_engine_oil(engine_oil)
        self.set_luggage(luggage)

    def get_max_speed(self): return self.__max_speed
    def get_capacity(self): return self.__capacity
    def get_fuel_tank(self): return self.__fuel_tank
    def get_engine_oil_capacity(self): return self.__engine_oil_capacity
    def get_luggage_spaces(self): return self.__luggage_spaces

    max_speed = property(get_max_speed)
    capacity = property(get_capacity)
    fuel_tank = property(get_fuel_tank)
    engine_oil_capacity = property(get_engine_oil_capacity)
    luggage_spaces = property(get_luggage_spaces)

    def get_speed(self): return self.__speed
    def set_speed(self, v):
        if not (0 <= v <= self.__max_speed):
            raise ValueError("speed: 0..max_speed")
        self.__speed = v
    speed = property(get_speed, set_speed)

    def get_distance(self): return self.__distance
    def set_distance(self, v):
        if v < 0:
            raise ValueError("distance >= 0")
        self.__distance = v
    distance = property(get_distance, set_distance)

    def get_passengers(self): return list(self.__passengers)
    def set_passengers(self, lst):
        if not isinstance(lst, list):
            raise TypeError("passengers должен быть списком")
        if len(lst) > self.__capacity:
            raise ValueError("превышена capacity")
        self.__passengers = list(lst)
    passengers = property(get_passengers, set_passengers)

    def get_empty_seats(self): return self.__empty_seats
    def set_empty_seats(self, v):
        if not (0 <= v <= self.__capacity):
            raise ValueError("empty_seats: 0..capacity")
        self.__empty_seats = v
    empty_seats = property(get_empty_seats, set_empty_seats)

    def get_seats_occupied(self): return self.__seats_occupied
    def set_seats_occupied(self, v):
        if not (0 <= v <= self.__capacity):
            raise ValueError("seats_occupied: 0..capacity")
        self.__seats_occupied = v
    seats_occupied = property(get_seats_occupied, set_seats_occupied)

    def get_fuel(self): return self.__fuel
    def set_fuel(self, v):
        if not (0 <= v <= self.__fuel_tank):
            raise ValueError("fuel: 0..fuel_tank")
        self.__fuel = float(v)
    fuel = property(get_fuel, set_fuel)

    def get_engine_oil(self): return self.__engine_oil
    def set_engine_oil(self, v):
        if not (0 <= v <= self.__engine_oil_capacity):
            raise ValueError("engine_oil: 0..engine_oil_capacity")
        self.__engine_oil = float(v)
    engine_oil = property(get_engine_oil, set_engine_oil)

    def get_luggage(self): return list(self.__luggage)
    def set_luggage(self, lst):
        if not isinstance(lst, list):
            raise TypeError("luggage должен быть списком")
        if len(lst) > self.__luggage_spaces:
            raise ValueError("превышено luggage_spaces")
        self.__luggage = list(lst)
    luggage = property(get_luggage, set_luggage)

    def print_values(self):
        print({
            "speed": self.__speed,
            "distance": self.__distance,
            "max_speed": self.__max_speed,
            "passengers": list(self.__passengers),
            "capacity": self.__capacity,
            "empty_seats": self.__empty_seats,
            "seats_occupied": self.__seats_occupied,
            "fuel_tank": self.__fuel_tank,
            "fuel": self.__fuel,
            "engine_oil_capacity": self.__engine_oil_capacity,
            "engine_oil": self.__engine_oil,
            "luggage_spaces": self.__luggage_spaces,
            "luggage": list(self.__luggage),
        })

class ScooterB:
    def __init__(self, speed, distance, max_speed, passengers, capacity,
                 empty_seats, seats_occupied, fuel_tank, fuel,
                 engine_oil_capacity, engine_oil, luggage_spaces, luggage):
        self.__speed = 0
        self.__distance = 0
        self.__max_speed = max_speed
        self.__passengers = []
        self.__capacity = capacity
        self.__empty_seats = 0
        self.__seats_occupied = 0
        self.__fuel_tank = fuel_tank
        self.__fuel = 0.0
        self.__engine_oil_capacity = engine_oil_capacity
        self.__engine_oil = 0.0
        self.__luggage_spaces = luggage_spaces
        self.__luggage = []

        self.speed = speed
        self.distance = distance
        self.passengers = passengers
        self.empty_seats = empty_seats
        self.seats_occupied = seats_occupied
        self.fuel = fuel
        self.engine_oil = engine_oil
        self.luggage = luggage

    @property
    def max_speed(self): return self.__max_speed
    @property
    def capacity(self): return self.__capacity
    @property
    def fuel_tank(self): return self.__fuel_tank
    @property
    def engine_oil_capacity(self): return self.__engine_oil_capacity
    @property
    def luggage_spaces(self): return self.__luggage_spaces

    @property
    def speed(self): return self.__speed
    @speed.setter
    def speed(self, v):
        if not (0 <= v <= self.__max_speed):
            raise ValueError("speed: 0..max_speed")
        self.__speed = v

    @property
    def distance(self): return self.__distance
    @distance.setter
    def distance(self, v):
        if v < 0:
            raise ValueError("distance >= 0")
        self.__distance = v

    @property
    def passengers(self): return list(self.__passengers)
    @passengers.setter
    def passengers(self, lst):
        if not isinstance(lst, list):
            raise TypeError("passengers должен быть списком")
        if len(lst) > self.__capacity:
            raise ValueError("превышена capacity")
        self.__passengers = list(lst)

    @property
    def empty_seats(self): return self.__empty_seats
    @empty_seats.setter
    def empty_seats(self, v):
        if not (0 <= v <= self.__capacity):
            raise ValueError("empty_seats: 0..capacity")
        self.__empty_seats = v

    @property
    def seats_occupied(self): return self.__seats_occupied
    @seats_occupied.setter
    def seats_occupied(self, v):
        if not (0 <= v <= self.__capacity):
            raise ValueError("seats_occupied: 0..capacity")
        self.__seats_occupied = v

    @property
    def fuel(self): return self.__fuel
    @fuel.setter
    def fuel(self, v):
        if not (0 <= v <= self.__fuel_tank):
            raise ValueError("fuel: 0..fuel_tank")
        self.__fuel = float(v)

    @property
    def engine_oil(self): return self.__engine_oil
    @engine_oil.setter
    def engine_oil(self, v):
        if not (0 <= v <= self.__engine_oil_capacity):
            raise ValueError("engine_oil: 0..engine_oil_capacity")
        self.__engine_oil = float(v)

    @property
    def luggage(self): return list(self.__luggage)
    @luggage.setter
    def luggage(self, lst):
        if not isinstance(lst, list):
            raise TypeError("luggage должен быть списком")
        if len(lst) > self.__luggage_spaces:
            raise ValueError("превышено luggage_spaces")
        self.__luggage = list(lst)

    def print_values(self):
        print({
            "speed": self.__speed,
            "distance": self.__distance,
            "max_speed": self.__max_speed,
            "passengers": list(self.__passengers),
            "capacity": self.__capacity,
            "empty_seats": self.__empty_seats,
            "seats_occupied": self.__seats_occupied,
            "fuel_tank": self.__fuel_tank,
            "fuel": self.__fuel,
            "engine_oil_capacity": self.__engine_oil_capacity,
            "engine_oil": self.__engine_oil,
            "luggage_spaces": self.__luggage_spaces,
            "luggage": list(self.__luggage),
        })

class ScooterC:
    __max_speed: int
    __capacity: int
    __fuel_tank: float
    __engine_oil_capacity: float
    __luggage_spaces: int

    def __init__(self, speed, distance, passengers, empty_seats,
                 seats_occupied, fuel, engine_oil, luggage):
        self.__speed = 0
        self.__distance = 0
        self.__passengers = []
        self.__empty_seats = 0
        self.__seats_occupied = 0
        self.__fuel = 0.0
        self.__engine_oil = 0.0
        self.__luggage = []

        self.__max_speed = 120
        self.__capacity = 2
        self.__fuel_tank = 7.0
        self.__engine_oil_capacity = 1.2
        self.__luggage_spaces = 3

        self.set_speed(speed)
        self.set_distance(distance)
        self.set_passengers(passengers)
        self.set_empty_seats(empty_seats)
        self.set_seats_occupied(seats_occupied)
        self.set_fuel(fuel)
        self.set_engine_oil(engine_oil)
        self.set_luggage(luggage)

    @private
    def __check_non_negative(self, name, value):
        if value < 0:
            raise ValueError(f"{name} не может быть отрицательным")

    @private
    def __check_range(self, name, value, max_value):
        if not (0 <= value <= max_value):
            raise ValueError(f"{name} должно быть в диапазоне 0..{max_value}")

    @private
    def __check_list_length(self, name, lst, max_len):
        if not isinstance(lst, list):
            raise TypeError(f"{name} должно быть списком")
        if len(lst) > max_len:
            raise ValueError(f"Количество элементов {name} не может превышать {max_len}")

    def get_speed(self): return self.__speed
    def set_speed(self, value):
        self.__check_range("speed", value, self.__max_speed)
        self.__speed = value

    def get_distance(self): return self.__distance
    def set_distance(self, value):
        self.__check_non_negative("distance", value)
        self.__distance = value

    def get_passengers(self): return list(self.__passengers)
    def set_passengers(self, passengers):
        self.__check_list_length("passengers", passengers, self.__capacity)
        self.__passengers = list(passengers)

    def get_empty_seats(self): return self.__empty_seats
    def set_empty_seats(self, value):
        self.__check_range("empty_seats", value, self.__capacity)
        self.__empty_seats = value

    def get_seats_occupied(self): return self.__seats_occupied
    def set_seats_occupied(self, value):
        self.__check_range("seats_occupied", value, self.__capacity)
        self.__seats_occupied = value

    def get_fuel(self): return self.__fuel
    def set_fuel(self, value):
        self.__check_range("fuel", value, self.__fuel_tank)
        self.__fuel = float(value)

    def get_engine_oil(self): return self.__engine_oil
    def set_engine_oil(self, value):
        self.__check_range("engine_oil", value, self.__engine_oil_capacity)
        self.__engine_oil = float(value)

    def get_luggage(self): return list(self.__luggage)
    def set_luggage(self, luggage):
        self.__check_list_length("luggage", luggage, self.__luggage_spaces)
        self.__luggage = list(luggage)

    def get_max_speed(self): return self.__max_speed
    def get_capacity(self): return self.__capacity
    def get_fuel_tank(self): return self.__fuel_tank
    def get_engine_oil_capacity(self): return self.__engine_oil_capacity
    def get_luggage_spaces(self): return self.__luggage_spaces

    def print_values(self):
        print({
            "speed": self.__speed,
            "distance": self.__distance,
            "max_speed": self.__max_speed,
            "passengers": self.__passengers,
            "capacity": self.__capacity,
            "empty_seats": self.__empty_seats,
            "seats_occupied": self.__seats_occupied,
            "fuel_tank": self.__fuel_tank,
            "fuel": self.__fuel,
            "engine_oil_capacity": self.__engine_oil_capacity,
            "engine_oil": self.__engine_oil,
            "luggage_spaces": self.__luggage_spaces,
            "luggage": self.__luggage,
        })
