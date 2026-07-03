#Abstraction បង្ហាញអ្វីតែចាំបាច់ 
from abc import ABC, abstractmethod

class Bank:
    @abstractmethod
    def inrerest(self):
        pass

class ACELEDA(Bank):
    def interest(self):
        print("Interest is 5%") 

class ABA(Bank):
    def interest(self):
        print("Interest is 6.7%")

b = Bank()
b = ACELEDA()
b.interest()
b = ABA()
b.interest()
