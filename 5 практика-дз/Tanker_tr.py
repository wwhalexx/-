from Tanker import TankerConvoy

convoy = TankerConvoy()
convoy.shuffle()

chosen = set()

while len(chosen) < len(convoy.train):
    try:
        user_input = input("Введите номер танкера (1–56) или 'q' для выхода: ").strip()
        if user_input.lower() == 'q':
            break
        num = int(user_input)
        if 1 <= num <= 56:
            if num not in chosen:
                tanker = convoy.get(num - 1)
                print(tanker)
                chosen.add(num)
            else:
                print("Этот танкер уже выбран.")
        else:
            print("Номер вне диапазона 1–56.")
    except ValueError:
        print("Ошибка: введите число от 1 до 56 или 'q' для выхода.")

print("Выбор танкеров завершён.")