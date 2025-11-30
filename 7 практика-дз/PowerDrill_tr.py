from PowerDrill import Tool, PowerDrill

a = Tool('Отвёртка', 'Bosch', '0.5 кг', 'сталь')
b = Tool('Молоток', 'Stanley', '1 кг', 'сталь')
c = Tool('Пила', 'Makita', '2 кг', 'алюминий')
d = PowerDrill('Дрель', 'Bosch', '1.5 кг', 'металл', '12В')
e = PowerDrill('Дрель', 'Makita', '1.3 кг', 'пластик', '18В')
f = PowerDrill('Дрель', 'DeWalt', '1.8 кг', 'металл', '24В')

ToolBox  = [a, b, c, d, e, f]
for i in ToolBox:
    print(i.ToolInfo())