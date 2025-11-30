class Excavator:
    def __init__(self, bucket_capacity, arm_reach):
        self.__bucket_capacity = bucket_capacity
        self.__arm_reach = arm_reach

    @property
    def bucket_capacity(self):
        return self.__bucket_capacity

    @bucket_capacity.setter
    def bucket_capacity(self, val):
        self.__bucket_capacity = val

    @property
    def arm_reach(self):
        return self.__arm_reach

    @arm_reach.setter
    def arm_reach(self, val):
        self.__arm_reach = val

    def dig(self):
        return "Экскаватор копает"

    def start_engine(self):
        return "Запуск двигателя экскаватора"


class Bulldozer:
    def __init__(self, blade_width, engine_power, ground_pressure):
        self.__blade_width = blade_width
        self.__engine_power = engine_power
        self.__ground_pressure = ground_pressure

    @property
    def blade_width(self):
        return self.__blade_width

    @blade_width.setter
    def blade_width(self, val):
        self.__blade_width = val

    @property
    def engine_power(self):
        return self.__engine_power

    @engine_power.setter
    def engine_power(self, val):
        self.__engine_power = val

    @property
    def ground_pressure(self):
        return self.__ground_pressure

    @ground_pressure.setter
    def ground_pressure(self, val):
        self.__ground_pressure = val

    def push_soil(self):
        return "Бульдозер перемещает материалы"

    def start_engine(self):
        return "Запуск двигателя бульдозера"

    def level_ground(self):
        return "Площадка выровнена"


class Crane:
    def __init__(self,  max_load, boom_length, rotation_speed, counterweight):
        self.__max_load = None
        self.__boom_length = None
        self.__rotation_speed = None
        self.__counterweight = None

    @property
    def max_load(self):
        return self.__max_load

    @max_load.setter
    def max_load(self, val):
        self.__max_load = val

    @property
    def boom_length(self):
        return self.__boom_length

    @boom_length.setter
    def boom_length(self, val):
        self.__boom_length = val

    @property
    def rotation_speed(self):
        return self.__rotation_speed

    @rotation_speed.setter
    def rotation_speed(self, val):
        self.__rotation_speed = val

    @property
    def counterweight(self):
        return self.__counterweight

    @counterweight.setter
    def counterweight(self, val):
        self.__counterweight = val

    def lift_load(self):
        return "Кран поднимает груз"


class ConstructionEquipment(Excavator, Bulldozer, Crane):
    def __init__(
        self,
        bucket_capacity,
        arm_reach,
        blade_width,
        engine_power,
        ground_pressure,
        max_load,
        boom_length,
        rotation_speed,
        counterweight,
    ):
        super(ConstructionEquipment, self).__init__(bucket_capacity, arm_reach)
        super(Excavator, self).__init__(blade_width, engine_power, ground_pressure)
        super(Bulldozer, self).__init__( max_load, boom_length, rotation_speed, counterweight)

    def build_site(self):
        steps = [
            Excavator.start_engine(self),
            Bulldozer.start_engine(self),
            self.dig(),
            self.level_ground(),
            self.lift_load(),
            self.push_soil(),
        ]
        return steps

    def state(self):
        return {
            "bucket_capacity": self.bucket_capacity,
            "arm_reach": self.arm_reach,
            "blade_width": self.blade_width,
            "engine_power": self.engine_power,
            "ground_pressure": self.ground_pressure,
            "max_load": self.max_load,
            "boom_length": self.boom_length,
            "rotation_speed": self.rotation_speed,
            "counterweight": self.counterweight,
        }


if __name__ == "__main__":
    ce = ConstructionEquipment(
        bucket_capacity=1.2,
        arm_reach=9.5,
        blade_width=3.2,
        engine_power=250,
        ground_pressure=0.65,
        max_load=15000,
        boom_length=40,
        rotation_speed=3.5,
        counterweight=8000,
    )

    print("Состояние техники:")
    for k, v in ce.state().items():
        print(f" {k}: {v}")

    print("Строим объект:")
    for step in ce.build_site():
        print(step)
