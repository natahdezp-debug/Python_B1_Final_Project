from abc import ABC, abstractmethod
from .food_package import *  #Importamos todo el contenido del módulo food_package

''' Creamos la clase abstracta Product y con las funciónes abstractas "type" y "foodPackage"
de manera que las classes que hereden de Product deban implementar dichas funciones'''
class Product(ABC):
    def __init__(self,id:str,name:str,price:float):
      self.id = id
      self.name = name
      self.price = price     
    
    def describe(self):
        return f"Product - Type: {self.type()}, Name: {self.name}, Id: {self.id} , Price: {self.price} , {self.foodPackage().describe()}."   
    
    @abstractmethod
    def type(self) -> str:
        pass
    @abstractmethod
    def foodPackage(self)->FoodPackage:
        pass  

class Hamburger(Product):
    def __init__(self,id:str,name:str,price:float):
        super().__init__(id,name,price)
    #La función type() devuelve el nombre del producto al que se referencia
    def type(self) -> str:
        return "Hamburguer"
    #La función foodPackage llama a la clase Wrapping() del módulo "food_package", ubicado en el paquete "products"
    def foodPackage(self) -> FoodPackage:
        return Wrapping()
        
class Soda(Product):
    #Write your code here
    def __init__(self,id:str,name:str,price:float):
        super().__init__(id,name,price)
    def type(self) -> str:
        return "Soda"
    #La función foodPackage llama a la clase Bottle() del módulo "food_package", ubicado en el paquete "products"
    def foodPackage(self) -> FoodPackage:
        return Bottle()

class Drink(Product):
    #Write your code here
    def __init__(self,id:str,name:str,price:float):
        super().__init__(id,name,price)  
    def type(self) -> str:
        return "Drink"
    #La función foodPackage llama a la classe Glass() del módulo "food_package", ubicado en el paquete "products"
    def foodPackage(self) -> FoodPackage:
        return Glass()

class HappyMeal(Product):
    #Write your code here
    def __init__(self,id:str,name:str,price:float):
        super().__init__(id,name,price)
    def type(self) -> str:
        return "HappyMeal"
    #La función foodPackage llama a la classe Box() del módulo "food_package", ubicado en el paquete "products"
    def foodPackage(self) -> FoodPackage:
        return Box()