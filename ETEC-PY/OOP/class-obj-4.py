#Encapsulation លាក់ data ខាងក្នុង class "Private data"
class Bank:
    def __init__(self, balance):
        self.__balance = balance
    def show_balance(self):
        self.__balance = self.__balance + 100
        print("Balance:", self.__balance)
    
    
bank = Bank(1000)
# print(bank.get_balance())
bank.show_balance()
# print(bank.get_balance())