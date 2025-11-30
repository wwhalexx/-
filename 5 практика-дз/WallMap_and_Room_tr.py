from WallMap_and_Room import WallMap, Room

room1 = Room(5, 4, 3)
room1.add_map(WallMap(1, 1.5))

room2 = Room(6, 5, 2.8)
room2.add_map(WallMap(2, 1.5))
room2.add_map(WallMap(1, 1))

room3 = Room(4, 3, 2.5)

print(f"Комната 1: площадь под покраску = {room1.get_area_to_cover():.2f} м^2")
print(f"Комната 2: площадь под покраску = {room2.get_area_to_cover():.2f} м^2")
print(f"Комната 3: площадь под покраску = {room3.get_area_to_cover():.2f} м^2")