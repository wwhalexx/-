class WallMap:
    
    def __init__(self, width: int, height: int):

        self.width = width
        self.height = height


class Room:
    def __init__(self, width: float, length: float, height: float):  
        if width <= 0 or length <= 0 or height <= 0:
            raise ValueError("Размеры комнаты должны быть положительными числами.")
        self.width = width
        self.length = length
        self.height = height
        self.maps: list[WallMap] = []

    def add_map(self, map: WallMap) -> None:
        self.maps.append(map)

    def get_area_to_cover(self) -> float:
        full_area =  (self.length + self.width) * 2 * self.height

        for i in self.maps:
            full_area -= i.width*i.height

        return full_area

    def get_paint_liters(self, coverage: float) -> float:
        return self.get_area_to_cover() / coverage
        
