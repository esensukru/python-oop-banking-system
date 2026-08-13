class Account:
    def __init__(self, owner, balance):
        self.owner = owner
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"{amount} TL deposited.")
        else:
            print("Invalid amount!")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount!")
        elif amount <= self.__balance:
            self.__balance -= amount
            print(f"{amount} TL withdrawn.")
        else:
            print("Insufficient balance!")

    def get_balance(self):
        return self.__balance

    def account_info(self):
        print(f"Account Owner: {self.owner}")
        print(f"Current Balance: {self.__balance} TL")


class SavingsAccount(Account):
    def __init__(self, owner, balance, interest_rate):
        super().__init__(owner, balance)
        self.interest_rate = interest_rate

    def apply_interest(self):
        balance = self.get_balance()
        interest = balance * self.interest_rate / 100

        self.deposit(interest)

    def account_info(self):
        super().account_info()
        print(f"Interest Rate: %{self.interest_rate}")


class CheckingAccount(Account):
    def __init__(self, owner, balance):
        super().__init__(owner, balance)

    def account_info(self):
        super().account_info()
        print("Account Type: Checking Account")


class Customer:
    def __init__(self, name):
        self.name = name
        self.accounts = []

    def add_account(self, account):
        self.accounts.append(account)

    def show_accounts(self):
        for account in self.accounts:
            account.account_info()
            print("--------")


customer1 = Customer("Customer")

account1 = CheckingAccount("Customer", 20000)
account2 = SavingsAccount("Customer", 10000, 20)

customer1.add_account(account1)
customer1.add_account(account2)

customer1.show_accounts()