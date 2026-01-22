#Write your code here
from abc import ABC, abstractmethod

''' Creamos la clase abstracta FoodPackage con las funciónes abstractas "pack", "material" y "describe",
de manera que las classes que hereden de FoockPackage deban implementar dichas funciones'''

class FoodPackage (ABC): 
    @abstractmethod
    def pack(self)  -> str:
        pass
    @abstractmethod
    def material(self) -> str:
        pass
    #La función desribe imprime los resultados de pack() y material()
    def describe(self):
        return f"Empaque: {self.pack()} , Material: {self.material()}"    

#Clase para describir el tipo de embalaje del alimento así como el material    
class Wrapping(FoodPackage):  
  
  def pack(self):
     return "Food Wrap Paper"
  def material(self):
     return "Aluminium"

#Clase para describir el tipo de empaque de la bebida  así como el material
class Bottle(FoodPackage):  
  
  def pack(self):
     return "Medium bottle"
  def material(self):
     return "Plastic"
  
#Clase para describir el tipo de empaque de la bebida  así como el material     
class Glass(FoodPackage):  

  def pack(self):
     return "Medium glass"
  def material(self):
     return "Paper cup"
  
#Clase para describir el tipo de empaque del alimento, así como el material
class Box(FoodPackage):  
  #Write your code here
  def pack(self):
     return "Medium box"
  def material(self):
     return "Cardboard"