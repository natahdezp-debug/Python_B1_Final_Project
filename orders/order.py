from users import *
from products import *

class Order:
  def __init__(self, cashier:Cashier, customer:Customer):
    self.cashier = cashier
    self.customer = customer
    self.products = []

  def add(self, product : Product):
    self.products.append(product)

  def rm(self, index : int):
    self.products.remove(self.products[index])

  def calculateTotal(self) -> float:
    result = 0
    for product in self.products:
      result += product.price
    return result
  
  def show(self):    
    print("Hola: " + self.customer.describe())
    print("Fue atendido por: " + self.cashier.describe())
    for product in self.products:
      print(product.describe())
    print(f"Precio total: {self.calculateTotal()}")
