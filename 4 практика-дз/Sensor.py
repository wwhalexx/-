class Sensor:

    registry = {}

    def __new__(cls, name: str, type: str):
        if str(name)[:7] != 'sensor_':
            raise ValueError("Сенсор должен иметь префикс 'sensor_'")
        sensor_id = str(name)[7:]
        instance = super().__new__(cls)
        cls.registry[sensor_id] = instance
        setattr(instance, f"s{sensor_id}", type)
        return instance
    
    def __init__(self, name: str, type: str):
        # self.name = name
        # self.type = type
        pass


