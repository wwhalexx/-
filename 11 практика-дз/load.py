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


class ConstructionAcceleration:
    K_0_10 = 0.20
    ETA_0_10 = 0.78

    K_10_20 = 0.52

    # для шагов 2.5 км/ч
    K_STEPS_10_20 = [
        (10, 12.5, 0.52),
        (12.5, 15, 0.60),
        (15, 17.5, 0.68),
        (17.5, 20, 0.76),
    ]

    def __init__(self, mass_kg: float, power_hp: float):
        self.mass_kg = mass_kg
        self.power_hp = power_hp

    def _segment_time(self, k: float, eta: float = 1.0) -> float:
        return k * self.mass_kg / (self.power_hp * eta)

    def time_0_10(self) -> float:
        return self._segment_time(self.K_0_10, self.ETA_0_10)

    def time_10_20(self) -> float:
        return self._segment_time(self.K_10_20)

    def time_10_20_detailed(self):
        parts = []
        total = 0.0
        for v1, v2, k in self.K_STEPS_10_20:
            t = self._segment_time(k)
            total += t
            parts.append((f"{v1}-{v2}", t))
        return total, parts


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
    def __init__(self, name, bucket_capacity, arm_reach,
                 blade_width, engine_power, ground_pressure):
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


class ConstructionEquipment(LoadSensorMixin, ConstructionAcceleration, Crane):
    def __init__(self, name, bucket_capacity, arm_reach, blade_width,
                 engine_power, ground_pressure, max_load,
                 boom_length, rotation_speed, counterweight,
                 mass_kg):
        LoadSensorMixin.__init__(self, max_load)
        ConstructionAcceleration.__init__(self, mass_kg, engine_power)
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
            f"t(0–10) = {self.time_0_10():.2f} с",
            f"t(10–20) = {self.time_10_20():.2f} с",
        ]
        return [s for s in steps if s]


if __name__ == "__main__":
    excavator = ConstructionEquipment(
        name="Экскаватор",
        bucket_capacity=1.2,
        arm_reach=9.5,
        blade_width=3.0,
        engine_power=250,
        ground_pressure=0.6,
        max_load=5,
        boom_length=30,
        rotation_speed=3.0,
        counterweight=6000,
        mass_kg=12000,
    )

    bulldozer = ConstructionEquipment(
        name="Бульдозер",
        bucket_capacity=0.0,
        arm_reach=0.0,
        blade_width=3.5,
        engine_power=400,
        ground_pressure=0.7,
        max_load=0,
        boom_length=0,
        rotation_speed=0,
        counterweight=0,
        mass_kg=18000,
    )

    crane = ConstructionEquipment(
        name="Кран",
        bucket_capacity=0.5,
        arm_reach=15.0,
        blade_width=0.0,
        engine_power=200,
        ground_pressure=0.5,
        max_load=10,
        boom_length=40,
        rotation_speed=3.5,
        counterweight=8000,
        mass_kg=9000,
    )

    print("Экскаватор:")
    print(f"  t(0–10) = {excavator.time_0_10():.2f}")
    print(f"  t(10–20) = {excavator.time_10_20():.2f}")
    total, parts = excavator.time_10_20_detailed()
    print("  Разгон 10–20 по шагам:", parts, "сумма:", total)

    print("\nБульдозер:")
    print(f"  t(0–10) = {bulldozer.time_0_10():.2f}")
    print(f"  t(10–20) = {bulldozer.time_10_20():.2f}")

    print("\nКран:")
    print(f"  t(0–10) = {crane.time_0_10():.2f}")
    print(f"  t(10–20) = {crane.time_10_20():.2f}")
