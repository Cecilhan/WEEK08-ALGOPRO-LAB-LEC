class Account:
    def __init__(self, init_balance=50):
        self.balance = init_balance

    def get_balance(self):
        return self.balance

    def deposit(self, amt):
        if amt > 0:
            self.balance += amt
            return True
        return False

    def withdraw(self, amt):
        if 0 < amt <= self.balance:
            self.balance -= amt
            return True
        return False




class Customer:
    def __init__(self, f, l):
        self.first_name = f
        self.last_name = l
        self.account= None

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    def getFirstName(self):
        return self.first_name
        
    def getLastName(self):
        return self.last_name
        
    def getAccount(self):
        return self.account
        
    def setAccount(self, account):
        self.account = account




class Bank:
    def __init__(self, b_name,):
        self.bank_name = b_name
        self.Number_of_customer = 0
        self.customer = []


    def add_customer(self, f, l):
        new_customer = Customer(f, l)
        self.Number_of_customer += 1
        self.customer.append(new_customer)

    def get_num_of_customer(self):
        return self.Number_of_customer

ClarkAccount = Account()
ClarkAccount.deposit(200)
ClarkAccount.withdraw(50)
print(ClarkAccount.get_balance())

Clarkcust = Customer("Clark", "Kent")
Clarkcust.setAccount(ClarkAccount)

Cbank = Bank("Cecil's Bank")
Cbank.customer.append(Clarkcust)
Cbank.Number_of_customer += 1  


print(Cbank)
print("Number of customers:", Cbank.get_num_of_customer())

print(f"{Clarkcust} has a balance of {Clarkcust.getAccount().get_balance()}")




        
