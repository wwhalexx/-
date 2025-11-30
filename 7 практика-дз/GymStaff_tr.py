from GymStaff import TowelBot, Trainer, FrontDesk

towely = TowelBot('Санечек')
print(towely.work())

trainer = Trainer('Колян')
front_desk = FrontDesk('Ванек')

print(trainer.work())
print(front_desk.work())

