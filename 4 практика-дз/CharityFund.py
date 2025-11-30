class CharityFund:

    def __init__(self):
        self.donors = {}

    def register_donor(self, id: int, payment: int):
        if id not in self.donors:
            self.donors[id] = payment
            print(f'Донор {id} зарегистрирован с балансом {payment}')
        else:
            print('Такой ID существует')
        
    def accept_donation(self, id: int, amount: int):
        if id in self.donors:
            self.donors[id] += amount
            print(f'Донор {id} пополнил баланс на {amount}. Новый баланс: {self.donors[id]}')
        else:
            print('Ошибка')
        
    def distribute_funds(self, id: int, amount: int):
        if id in self.donors:
            if self.donors[id] > amount:
                self.donors[id] -= amount
                print(f'Списано {amount} у {id}. Остаток: {self.donors[id]}')
            else:
                print(f'Недостаточно средств у {id}. Баланс: {self.donors[id]}')
        else:
            print('Такой ID существует')
        
    def check_donor_balance(self, id : int):
        if id in self.donors:
            print(f'Баланс {id}: {self.donors[id]}')
        else:
            print(f'Ошибка: донор {id} не найден.')
    
