class AutoLevelMixin:
    def check_slope(self):
        return "Уклон: 8 градусов."

    def adjust_stabilizers(self):
        return "Стабилизаторы отрегулированы."

    def confirm_level(self):
        return "Платформа выровнена."


class LoadSensorMixin:
    def __init__(self, max_load):
        self.max_load = max_load
        self.current_load = 0

    def measure_load(self, load):
        self.current_load = load
        return f"Нагрузка: {self.current_load} тонн."

    def warn_overload(self):
        if self.current_load >= self.max_load * 0.95:
            return "Предупреждение: близко к пределу!"
        return ""

    def block_lift(self):
        if self.current_load > self.max_load:
            return "Подъём заблокирован."
        return "Подъём разрешён."


class Machine:
    def __init__(self, name: str):
        self.name = name


class Excavator(AutoLevelMixin, Machine):
    def __init__(self, name, bucket_capacity, arm_reach):
        Machine.__init__(self, name)
        self.bucket_capacity = bucket_capacity
        self.arm_reach = arm_reach

    def dig(self):
        return "Копка выполнена"

    def start_engine(self):
        return "Двигатель запущен"


class Bulldozer(Excavator):
    def __init__(self, name, bucket_capacity, arm_reach, blade_width, engine_power, ground_pressure):
        super().__init__(name, bucket_capacity, arm_reach)
        self.blade_width = blade_width
        self.engine_power = engine_power
        self.ground_pressure = ground_pressure

    def level_ground(self):
        return "Грунт выровнен"

    def push_soil(self):
        return "Материалы перемещены"


class Crane(Bulldozer):
    def __init__(self, name, bucket_capacity, arm_reach, blade_width,
                 engine_power, ground_pressure, max_load,
                 boom_length, rotation_speed, counterweight):
        super().__init__(name, bucket_capacity, arm_reach,
                         blade_width, engine_power, ground_pressure)
        self.max_load = max_load
        self.boom_length = boom_length
        self.rotation_speed = rotation_speed
        self.counterweight = counterweight

    def lift_load(self):
        return "Груз поднят"


class ConstructionEquipment(LoadSensorMixin, Crane):
    def __init__(self, name, bucket_capacity, arm_reach, blade_width,
                 engine_power, ground_pressure, max_load,
                 boom_length, rotation_speed, counterweight):
        LoadSensorMixin.__init__(self, max_load)
        Crane.__init__(self, name, bucket_capacity, arm_reach, blade_width,
                       engine_power, ground_pressure, max_load,
                       boom_length, rotation_speed, counterweight)

    def workflow(self):
        steps = [
            self.check_slope(),
            self.adjust_stabilizers(),
            self.confirm_level(),
            self.measure_load(self.current_load),
            self.warn_overload(),
            self.block_lift(),
            self.start_engine(),
            self.dig(),
            self.level_ground(),
            self.lift_load(),
            self.push_soil(),
            f"Bucket capacity: {self.bucket_capacity} m^3, Blade width: {self.blade_width} m, Max load: {self.max_load} t"
        ]
        return [s for s in steps if s]


if __name__ == "__main__":
    ce = ConstructionEquipment(
        name="Универсальная строительная машина",
        bucket_capacity=1.2,
        arm_reach=9.5,
        blade_width=3.5,
        engine_power=250,
        ground_pressure=0.65,
        max_load=5,
        boom_length=40,
        rotation_speed=3.5,
        counterweight=8000,
    )

    ce.measure_load(4.8)
    print("\n".join(ce.workflow()))
