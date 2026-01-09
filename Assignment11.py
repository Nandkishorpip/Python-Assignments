# class Bank_Account:
#     def __init__(self):
#         self.balance = 0
#         print("Hello !! welcome to the withdraw & deposit machine")
#
#     def deposit(self):
#         amount = float(input("Enter the amount to deposit:"))
#         self.balance += amount
#         print("\n Amount Deposited:",amount)
#
#     def withdraw(self):
#         amount = float(input("Enter the amount to withdraw:"))
#         if self.balance >= amount:
#             self.balance -= amount
#             print("\n You withdraw:", amount)
#         else:
#             print("Insufficient balance")
#
#     def display(self):
#         print("\n Net available balance:",self.balance)
#
# s = Bank_Account()
# s.deposit()
# s.withdraw()
# s.display()

class Bank_Account:
    def __init__(self):
        self.balance = 0
        print("Hello! welcome to the withdraw and deposit machine")

    def deposit(self):
        amount = float(input("Enter the amount to deposit:"))
        self.balance += amount
        print("\n Amount Deposited:",amount)

    def withdraw(self):
        amount = float(input("Enter the amount to withdraw:"))
        if self.balance >= amount:
            self.balance -= amount
            print("you withdraw:",amount)
        else:
            print("insufficiant balance")

    def display(self):
        print("net available balance is:",self.balance)

s = Bank_Account()
s.deposit()
s.withdraw()
s.display()