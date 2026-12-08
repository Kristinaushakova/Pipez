class BankAccount:
    def __init__(self, owner, initial_balance):
        self.__owner = owner
        self.__balance = initial_balance
        self.__history = []

    def deposit(self, amount):
        if amount < 0:
            raise ValueError("Ошибка")
        else:
            self.__balance += amount
            self.__history.append(f"deposit: {amount}")

    def withdraw(self, amount):
        if amount < 0:
            raise ValueError("Ошибка")
        if amount > self.__balance:
            raise ValueError("Ошибка")
        else:
            self.__balance -= amount
            self.__history.append(f"withdraw: {amount}")

    @property
    def balance(self):
        return self.__balance

    def get_history(self):
        return self.__history

account = BankAccount("Кристина", 1000)


account.deposit(500)
account.withdraw(200)

print(account.balance)
print(account.get_history())
