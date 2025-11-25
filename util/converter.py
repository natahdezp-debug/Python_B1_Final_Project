from abc import ABC, abstractmethod
import pandas as pd
from users import *
from products import *
#Write your code here

class Converter(ABC):
  @abstractmethod
  def convert(self,dataFrame,*args) -> list:
      pass  
  def print(self, objects):
    for item in objects:
      print(item.describe())

class CashierConverter(Converter):
  def convert(self,dataFrame):   
    # Primero crearé una lista para los cajeros.
    cashierList = [] 

    # Conviertamos el dataframe en un diccionario.
    dictionary = dataFrame.to_dict()

    # Añadamos convirtamos uno por uno los registros del diccionario en cajeros.
    for key in dictionary["dni"]:
      # Metamoslos en la lista de cajeros.
      cashierList.append(Cashier(dictionary["dni"][key], dictionary["name"][key], dictionary["age"][key], dictionary["timetable"][key], dictionary["salary"][key]))

    # Devolvamos la lista
    return cashierList

class CustomerConverter(Converter):
  def convert(self,dataFrame):   
    # Primero crearé una lista para los clientes.
    customerList = [] 

    # Conviertamos el dataframe en un diccionario.
    dictionary = dataFrame.to_dict()

    # Añadamos convirtamos uno por uno los registros del diccionario en clientes.
    for key in dictionary["dni"]:
      # Metamoslos en la lista de clientes.
      customerList.append(Customer(dictionary["dni"][key], dictionary["name"][key], dictionary["age"][key], dictionary["email"][key], dictionary["postalcode"][key]))
    
    # Devolvamos la lista
    return customerList

class ProductConverter(Converter):
  def convert(self,dataFrame):   
    # Primero crearé una lista para los productos. 
    productList = [] 

    # Conviertamos el dataframe en un diccionario.
    dictionary = dataFrame.to_dict()

    # Añadamos convirtamos uno por uno los registros del diccionario en productos.
    for key in dictionary["id"]:
      # El ID contiene "HM"?
      if "HM" in dictionary["id"][key]:
        # Si, entonces es de tipo HappyMeal.
        productList.append(HappyMeal(dictionary["id"][key], dictionary["name"][key], dictionary["price"][key]))
      # No, entonces contiene una "H"?
      elif "H" in dictionary["id"][key]:
        # Si, entonces es de tipo Hamburger.
        productList.append(Hamburger(dictionary["id"][key], dictionary["name"][key], dictionary["price"][key]))
      # No, entonces contiene una "G"?
      elif "G" in dictionary["id"][key]:
        # Si, entonces es de tipo Soda.
        productList.append(Soda(dictionary["id"][key], dictionary["name"][key], dictionary["price"][key]))
      # No, entonces contiene una "B"?
      elif "B" in dictionary["id"][key]:
        # Si, entonces es de tipo Drink.
        productList.append(Drink(dictionary["id"][key], dictionary["name"][key], dictionary["price"][key]))
    
    # Devolvamos la lista
    return productList