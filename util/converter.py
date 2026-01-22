
from abc import ABC, abstractmethod
from .file_manager import *
from users import *
from products import *

class Converter(ABC):
  @abstractmethod
  def convert(self,dataFrame,*args) -> list:
      pass  
  def print(self, objects):
    for item in objects:
      print(item.describe())

class CashierConverter(Converter):
  #Aquí recibirá un dataFrame convertido por file_manager (de csv a dataframe) y crearemos un objeto de cada fila del dataFrame
  def convert(self,dataFrame,*args):    
    #Write your code here
    cashier_obj = []
    for i in dataFrame.itertuples(index=False):
        cashier_obj.append(
            Cashier(
                dni=i.dni,
                name=i.name,
                age=i.age,
                timeTable=i.timetable,
                salary=i.salary
            )
        )
    return cashier_obj
  
    

class CustomerConverter(Converter):
  #Write your code here
  def convert(self,dataFrame,*args):    
    #Write your code here
     customer_obj = []


     for i in dataFrame.itertuples(index=False):
        customer_obj.append(
           Customer(
              dni=i.dni,
              name=i.name,
              age=i.age,
              email=i.email,
              postalCode=i.postalcode
           )
        )
     return customer_obj

class ProductConverter(Converter):
  #Write your code here
  def convert(self,dataFrame,*args):
     products_obj = []

     dict = dataFrame.to_dict()
     
     for i in dict["id"]:
        
        if "B" in dict["id"][i]:
           products_obj.append(Drink(dict["id"][i], dict["name"][i], dict["price"][i]))
        elif "H" in dict["id"][i]:
           products_obj.append(Hamburger(dict["id"][i], dict["name"][i], dict["price"][i]))
        elif "HM" in dict["id"][i]:
           products_obj.append(HappyMeal(dict["id"][i], dict["name"][i], dict["price"][i]))
        elif "G" in dict["id"][i]:
           products_obj.append(Soda(dict["id"][i], dict["name"][i], dict["price"][i]))
    
     return products_obj
           
'''
#PROVA llegir cashiers CSV per despres convertir en DataFrame o el q sigui
cash = CSVFileManager("data/drinks.csv").read()
print(ProductConverter().convert(cash))

for i in ProductConverter().convert(cash):
   print(i.__dict__)

#aquí creem la variable amb la llista de objectes 
ej = ProductConverter().convert(cash)
#aquí imprimimos el describe de cada objecte
ProductConverter().print(ej)
'''

