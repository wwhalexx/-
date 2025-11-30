from Scooter import ScooterA, ScooterB, ScooterC
from accessify import private, protected

a1 = ScooterA(40, 10, 90, ["Ann"], 2, 1, 1, 5.0, 3.0, 1.0, 0.5, 2, ["bag"])
a2 = ScooterA(0, 0, 110, [], 1, 1, 0, 6.5, 0.0, 0.8, 0.0, 1, [])
a3 = ScooterA(60, 100, 120, ["A","B"], 2, 0, 2, 7.0, 6.0, 1.2, 1.0, 3, ["box","tool"])
a1.speed = 50; a1.fuel = 4.0; a1.engine_oil = 0.7; a1.luggage = ["bag","jacket"]
a2.passengers = ["Solo"]; a3.empty_seats = 0; a3.seats_occupied = 2
a1.print_values(); a2.print_values(); a3.print_values()
print('-'*100)
b1 = ScooterB(40, 10, 90, ["Ann"], 2, 1, 1, 5.0, 3.0, 1.0, 0.5, 2, ["bag"])
b2 = ScooterB(0, 0, 110, [], 1, 1, 0, 6.5, 0.0, 0.8, 0.0, 1, [])
b3 = ScooterB(60, 100, 120, ["A","B"], 2, 0, 2, 7.0, 6.0, 1.2, 1.0, 3, ["box","tool"])
b1.speed = 50; b1.fuel = 4.0; b1.engine_oil = 0.7; b1.luggage = ["bag","jacket"]
b2.passengers = ["Solo"]; b3.empty_seats = 0; b3.seats_occupied = 2
b1.print_values(); b2.print_values(); b3.print_values()
print('-'*100)
c1 = ScooterC(40, 10, ["Ann"], 1, 1, 3.0, 0.5, ["bag"])
c2 = ScooterC(0, 0, [], 1, 0, 0.0, 0.0, [])
c3 = ScooterC(60, 100, ["A","B"], 0, 2, 6.0, 1.0, ["box","tool"])
c1.set_speed(50); c1.set_fuel(4.0); c1.set_engine_oil(0.7); c1.set_luggage(["bag","jacket"])
c2.set_passengers(["Solo"]); c3.set_empty_seats(0); c3.set_seats_occupied(2)
c1.print_values(); c2.print_values(); c3.print_values()
