class Machine:
    def __init__(self, name: str):
        self.name = name


class Excavator(Machine):
    def __init__(self, name, bucket_capacity, arm_reach):
        super().__init__(name)
        self.bucket_capacity = bucket_capacity
        self.arm_reach = arm_reach

    def dig(self):
        return "Экскаватор копает"

    def start_engine(self):
        return "Запуск двигателя экскаватора"


class Bulldozer(Excavator):
    def __init__(self, name, bucket_capacity, arm_reach, blade_width, engine_power, ground_pressure):
        super().__init__(name, bucket_capacity, arm_reach)
        self.blade_width = blade_width
        self.engine_power = engine_power
        self.ground_pressure = ground_pressure

    def push_soil(self):
        return "Бульдозер перемещает материалы"

    def start_engine(self):
        return "Запуск двигателя бульдозера"

    def level_ground(self):
        return "Площадка выровнена"


class Crane(Bulldozer):
    def __init__(self, name, bucket_capacity, arm_reach, blade_width, engine_power, ground_pressure,
                 max_load, boom_length, rotation_speed, counterweight):
        super().__init__(name, bucket_capacity, arm_reach, blade_width, engine_power, ground_pressure)
        self.max_load = max_load
        self.boom_length = boom_length
        self.rotation_speed = rotation_speed
        self.counterweight = counterweight

    def lift_load(self):
        return "Кран поднимает груз"


class ConstructionEquipment(Crane):
    def __init__(self, name, bucket_capacity, arm_reach, blade_width, engine_power, ground_pressure,
                 max_load, boom_length, rotation_speed, counterweight):
        super().__init__(name, bucket_capacity, arm_reach, blade_width, engine_power, ground_pressure,
                         max_load, boom_length, rotation_speed, counterweight)
        print("Все компоненты строительной техники инициализированы.")

    def build_site(self):
        steps = [
            self.start_engine(),
            self.dig(),
            self.level_ground(),
            self.lift_load(),
            self.push_soil(),
        ]
        return steps


if __name__ == "__main__":
    ce = ConstructionEquipment(
        name="Универсальная строительная машина",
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

    print("Работа техники:")
    for step in ce.build_site():
        print("-", step)
