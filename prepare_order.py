"""
Ejercicio 1: Sistema de comida rápida
 
Implementar un paquete llamado ‘products' que tiene dos módulos: ‘food_package.py' y ‘product.py', con la siguiente estructura:

products/
        __init__.py
        food_package.py
        product.py

El módulo food_package.py contendrá una clase abstracta denominada 'FoodPackage' con dos funciones abstractas: 'def pack(self)  -> str ' y 'def material(self) -> str '. Esta clase nos permite crear un tipo específico de paquete o envoltura dependiendo del tipo de alimento a empacar, por ejemplo:

Un vaso de soda puede ser empacado en un paquete tipo vaso y el material puede ser cartón. 
Una hamburguesa puede ser empacada en un paquete tipo envoltura de papel y el material puede ser aluminio.

En el mismo módulo se deberán incluir las implementaciones concretas para cada una de las siguientes clases ‘Wrapping’, ‘Bottle’, ‘Glass’ y ‘Box’, es decir, estas deben implementar los métodos anteriores y devolver un valor. Por ejemplo, la clase ‘Wrapping’ se puede definir como:

class Wrapping(FoodPackage):  
  def pack(self):
    return "Food Wrap Paper"
  def material(self):
    return "Aluminium" 

El módulo 'product.py’ contendrá una clase abstracta denominada 'Product' con dos funciones abstractas: 'def type(self) -> str' y 'def foodPackage(self)-> FoodPackage. Esta clase nos permita crear un producto específico y relacionarlo con su tipo de empaque por ejemplo:

Un producto con código de barras G1, es una soda Sprite cuyo precio es de 5 euros, pertenece al tipo Soda y puede ser empacado en un paquete tipo vaso y el material puede ser cartón. 
Un producto con código de barras H1, es una hamburguesa Bacon  cuyo precio es de 15 euros, pertenece al tipo Hamburger y puede ser empacado en un paquete un paquete tipo envoltura de papel y el material puede ser aluminio.

En el mismo módulo se deberán incluir las implementaciones concretas para cada una de las clases ‘Hamburger’, ‘Soda’, ‘Drink’ y ‘HappyMeal’, es decir, de forma parecida al módulo anterior, estas deben implementar los métodos anteriores y devolver un valor. Por ejemplo, la clase ‘Hamburger’, se puede definir como:

class Hamburger(Product):
    def __init__(self, id:str, name:str, price:float):
        super().__init__(id,name,price)
    def type(self) -> str:
        return "Hamburger"
    def foodPackage(self) -> FoodPackage:
        return Wrapping()
        
Implementar un paquete llamado ‘users' que tiene un módulo ‘user.py', con la siguiente estructura:

users/
        __init__.py
        user.py

El módulo 'user.py' contendrá una clase abstracta denominada ‘User’ que tiene un constructor por defecto para los siguientes datos 'def __init__(self, dni:str, name:str, age:int) ', con una función abstracta: 'def describe(self) '.

Luego en el mismo módulo se deberán incluir las implementaciones concretas para cada una de las clases ‘Cashier’ y ‘Customer’, es decir, estas deben implementar los métodos anteriores y devolver un valor. Adicionalmente, estas clases se diferencian por los parámetros que reciben sus constructores, por tanto, debemos hacer uso de herencia para inicializar el constructor de la clase padre y agregar características propias a cada clase.  

Implementar un paquete llamado 'util' que tiene dos módulos, denominados 'file_manager.py' y 'converter.py’, con la siguiente estructura:

util/
        __init__.py
        file_manager.py
        converter.py

El módulo ‘file_manager.py' contendrá una clase ‘CSVFileManager’ la cual es una implementaciòn libre y debe incluir las funciones:

La función 'def read(self)' lee un archivo en formato CSV y permite exportar su resultado como un Data Frame.
La función 'def write(self, dataFrame)' convierte un Data Frame en un archivo CSV. Esta es una función opcional, se deja al estudiante la implementación.

Los archivos en formato CSV se encuentran en la ruta “data/”, a continuación, se describe el contenido de cada archivo:

cashiers.csv: Información de los cajeros que harán uso del sistema.
customers.csv: Información de los clientes que harán uso del sistema.
drinks.csv: Información de los diferentes tipos de bebidas.
sodas.csv: Información de los diferentes tipos de gaseosas.
hamburgers.csv: Información de los diferentes tipos de hamburguesas.
happyMeal.csv: Información de los diferentes tipos de happy meals.

El módulo 'converter.py' contendrá una clase denominada ‘Converter’ con una función abstracta para convertir las filas de un Data Frame en instancias de objetos. La función sería ‘def convert(self, dataFrame, *args) -> list’. Adicionalmente esta clase debe incluir un método que permite imprimir la información de los objetos ‘def print(self, list)’. En el mismo módulo se deberán incluir las implementaciones específicas que permitan leer los archivos en formato CSV y convertir sus filas en objetos de cada clase utilizando los paquetes product y users.

Implementar un paquete llamado 'orders' que tiene un módulo 'order.py', con la siguiente estructura:

orders/
        __init__.py
        order.py

El módulo 'order.py' contendrá una clase denominada ‘Order’ con un constructor ‘def __init__(self, cashier:Cashier, customer:Customer):’, el cual permite inicializar la clase con los datos del cajero, del cliente y la lista de productos vacía por defecto. Además, debe incluir tres funciones para agregar productos, calcular el total de la orden solicitada y mostrar la información de la orden que está siendo procesada. Las funciones son ‘def add(self, product: Product)', ' def calculateTotal(self) -> float' y ‘def show(self)’, respectivamente.

Finalmente tendremos una clase principal que se llamará ‘PrepareOrder’ en la cual se deberá realizar una implementación que permita integrar los diferentes módulos empleados para leer los archivos en formato CSV y convertirlos en objetos. La implementación de esta clase es libre, es decir, no indicaremos las funciones que debe contener, pero la funcionalidad de la clase debe permitir crear una opción de menú que permita buscar los clientes, los cajeros y los productos para finalmente crear una orden. 

Se sugiere utilizar los métodos de entrada de teclado para leer los datos del dni cajero, cliente e id de los productos. 


A grandes rasgos, la aplicación seguiría los siguientes pasos:

1)	Leer archivos en formato csv: 
a.	Leer cada archivo en formato csv: Utilizar una instancia de la clase 'CSVFileManager' y llamar al método 'read()'.
2)	Convertir a listas de objetos:
a.	Convertir cajeros: Función creada por el alumno  
b.	Convertir clientes: Función creada por el alumno 
c.	Convertir productos: Función creada por el alumno 
3)	Preparar Orden:
a.	Buscar cajero por dni: Función creada por el alumno y debe devolver una instancia de tipo cajero.
b.	Buscar cliente por dni. Función creada por el alumno y debe devolver una instancia de tipo cliente.
c.	Inicializar Orden: Utilizar una instancia la clase 'Order', e inicializar con su constructor por defecto.
d.	Mostrar productos a vender: Función creada por el alumno.
e.	Escoger productos: Función creada por el alumno.
f.	Agregar productos: Utilizar la instancia la clase 'Order', del paso c y llamar al método 'add()'.
4)	Mostrar Orden: Utilizar la instancia la clase 'Order', del paso c y llamar al método 'show()'


"""
import sys
from util import *
from orders import *
from users import *
from products import *
from pandas.errors import EmptyDataError

    
class PrepareOrder:
 #Write your code here
 #Cargamos todos los ficheros CSV para luego poder acceder directamente
    class read_csv:
        def cashiers_r_csv(self):
            return CSVFileManager("data/cashiers.csv").read()
        
        def customers_r_csv(self):    
            return CSVFileManager("data/customers.csv").read()
        
        def drinks_r_csv(self):
            return CSVFileManager("data/drinks.csv").read()
        
        def hamburgers_r_csv(self):    
            return CSVFileManager("data/hamburgers.csv").read()
        
        def happymeal_r_csv(self):
            return CSVFileManager("data/happyMeal.csv").read()
        
        def sodas_r_csv(self):
            return CSVFileManager("data/sodas.csv").read()
    
    class convert_csv:
        def convert_cashiers(self):
            read = PrepareOrder.read_csv()
            cashier_read = read.cashiers_r_csv()
            cashier_obj = CashierConverter().convert(cashier_read)
            Converter.print(self,cashier_obj)
            return cashier_obj   

        def convert_customers(self):
            read = PrepareOrder.read_csv()
            customers_read = read.customers_r_csv()
            customers_obj = CustomerConverter().convert(customers_read)
            Converter.print(self,customers_obj)
            return customers_obj
        
        def convert_drinks(self):
            read = PrepareOrder.read_csv()
            drinks_read = read.drinks_r_csv()
            drinks_obj = ProductConverter().convert(drinks_read)
            Converter.print(self,drinks_obj)
            return drinks_obj
        
        def convert_hamburger(self):
            read = PrepareOrder.read_csv()
            hamburger_read = read.hamburgers_r_csv()
            hamburger_obj = ProductConverter().convert(hamburger_read)
            Converter.print(self,hamburger_obj)
            return hamburger_obj
        
        def convert_happymeal(self):
            read = PrepareOrder.read_csv()
            happymeal_read = read.happymeal_r_csv()
            happymeal_obj = ProductConverter().convert(happymeal_read)
            Converter.print(self,happymeal_obj)
            return happymeal_obj
        
        def convert_sodas(self):
            read = PrepareOrder.read_csv()
            sodas_read = read.sodas_r_csv()
            sodas_obj = ProductConverter().convert(sodas_read)
            Converter.print(self,sodas_obj)
            return sodas_obj


class Comanda():

    def saludo():
        print("¡Bienvenido a Python Burger’s !Sabor, rapidez y sonrisas te esperan ¿Listo para ordenar?")
        data_in = input("Si deseas empezar el pedido, pulsa 's', si aún no deseas hacer la comanda, pulsa n' por favor")
        if data_in.upper() == "S":
            pass
        elif data_in.upper() == "N":
            print("Gracias por su visita")
            sys.exit()


    ''' En las siguientes funciones,que hay más lógica, he aplicado Excepciones para detectar errores y hacerlos
    un poco más concretos.'''
        

    @staticmethod
    def cajero_dni():

        print("Hola, estos son los cajeros disponibles")
        try:
            df_cashiers = CSVFileManager("data/cashiers.csv").read()
        except FileNotFoundError:
            print("Ups! El archivo cashiers.csv no existe")
            raise SystemExit("El archivo cashiers.csv no existe, finalizando programa")
        except Exception:
            print("Ups! Archivo encontrado pero parece que algo ha fallado")
            raise SystemExit("Archivo encontrado pero parece que algo ha fallado")
        
        if df_cashiers.empty:
            print ("Ups!El archivo cashiers.csv está vacío")
            raise EmptyDataError ("El archivo cashiers.csv está vacío")
        converter = CashierConverter()
        cashier_list = converter.convert(df_cashiers)
        converter.print(cashier_list)
        
        while True:
            data_in = input("Teclea el DNI del cajero que deseas por favor")
            for i in cashier_list:
                if str(i.dni) == data_in:
                    print(Cashier.describe(i))
                    return i
            print ("Ups! DNI no encontrado!")

    @staticmethod 
    def cliente_dni(cajero):
        
        try:
            df_customer = CSVFileManager("data/customers.csv").read()
        except FileNotFoundError:
            print("Ups! El archivo customers.csv no existe")
            raise SystemExit("El archivo customer.csv no existe, finalizando programa")
        except Exception:
            print("Ups! Archivo customers.csv encontrado pero parece que algo ha fallado")
            raise SystemExit("Archivo encontrado customers.csv pero parece que algo ha fallado")

        if df_customer.empty:
            print ("Ups!El archivo cashiers.csv está vacío")
            raise EmptyDataError ("El archivo cashiers.csv está vacío")

        converter = CustomerConverter()
        customer_list = converter.convert(df_customer)
        '''Aquí no tiene mucho sentido mostrar a un cliente todos los datos de los otros clientes
        Pero está en el enunciado y entiendo que es para ver que convertimos los ficheros y usamos fil_manager'''

        converter.print(customer_list) 
        while True:
            data_in = input("Ahora introduce tu número de usuario que es tu DNI por favor")
            
            for i in customer_list:
                if str(i.dni) == data_in:
                    print(Customer.describe(i))
                    print("Ahora...vamos a por lo que has venido!")
                    return i
            print("Ups! DNI no encontrado!")
    
class Pedir:
     global texto_select
    
     texto_select = ("Para seleccionar un producto, pulsa 's'\nSi deseas ver más productos"
         "pulsa 'c',\nSi quieres finalizar la comanda pulsa 'f'")
                  
     def mostrar_hamburguesas():
         
         '''Damos la opción de añadir en cada muestra de los productos, de manera que se pausa el programa
          en cada tipo de producto, y así lo escogen al momento. Al finalizar todos los productos pueden
           volver a verlos de nuevo por si se han dejado alguno ''' 
         
         print("Estas son nuestras hamburgesas")
         try:
            PrepareOrder().convert_csv().convert_hamburger()
         except FileNotFoundError:
            print("Ups! El archivo  no existe")
            raise SystemExit("El archivo no existe, finalizando programa")
             
         data_in = input(texto_select)
         # Los datos de entrada "data_in" los pasamos a mayúsculas todos cuando se condicionan 
         # ya que luego los ID de menús son en mayúsculas
         if data_in.upper() == "S":                         
            data_in = input("Teclea el ID del producto por favor")
            for i in PrepareOrder().convert_csv().convert_hamburger():
                if i.id == data_in.upper():
                    print("Seleccionado",i.id)
                    Pedido.add(i)
                    
                    for i in Pedido.products:
                        print(i.describe())

                    ''' Aquí daremos la opción de seleccionar los productos vistos, ver los productos
                    siguientes o finalizar la comanda, lo cuál los lleva a Pedir.show_comanda() para ver la 
                    comanda
                    
                    En función de la opción escogida, les lleva a la siguiente función de mostrar/escoger productos.
                    
                    En las demás funciones de mostrar_producto() será lo mismo que en la de mostrar_hamburguesas'''

                    data_in = input("Si quieres seleccionar otra hamburguesa, pulsa 's'\n" \
                    "Si quieres ver más productos presiona 'c'\nSi quieres finalizar la comanda pulsa 'f'")
                    
                    if data_in.upper() == "S":
                        return Pedir.mostrar_hamburguesas()
                        
                    elif data_in.upper() == "C":
                        return Pedir.mostrar_HappyMeal()
                        
                    elif data_in.upper() == "F":
                        return Pedir.show_comanda()
                        
            print("Producto no encontrado o fuera de carta")
            return Pedir.mostrar_hamburguesas()
            
         elif data_in.upper() == "C":
             return Pedir.mostrar_HappyMeal()
         elif data_in.upper() == "F":
             return Pedir.show_comanda()
             
         else:
             return Pedir.mostrar_hamburguesas()
               
     def mostrar_HappyMeal():
         print("Los divertidos happyMeal")
         try:
            PrepareOrder().convert_csv().convert_happymeal()
         except FileNotFoundError:
            print("Ups! El archivo no existe")
            raise SystemExit("El archivo no existe, finalizando programa")
         data_in = input(texto_select)
         
         if data_in.upper() == "S":
            data_in = input("Teclea el ID del producto por favor")
            for i in PrepareOrder().convert_csv().convert_happymeal():
                if i.id == data_in.upper():
                    print("seleccionado",i.id)
                    Pedido.add(i)
                    for i in Pedido.products:
                        print(i.describe())
                    data_in = input("Si quieres seleccionar otro happymeal, pulsa 's'\n" \
                    "Si quieres ver más productos pulsa 'c'\nSi quieres finalizar la comanda pulsa 'f'")
                    if data_in.upper() == "S":
                        return Pedir.mostrar_HappyMeal()
                    elif data_in.upper() == "C":
                        return Pedir.mostrar_drinks()
                    elif data_in.upper() == "F":
                        return Pedir.show_comanda()
                        
            print("Producto no encontrado o fuera de carta")
            return Pedir.mostrar_HappyMeal()

         elif data_in.upper() == "C":
             return Pedir.mostrar_drinks()
         elif data_in.upper() == "F":
             return Pedir.show_comanda()
             
         
     def mostrar_drinks():
         print("Tienes sed? Surtido de bebidas sin gas")
         try:
            PrepareOrder().convert_csv().convert_drinks()
         except FileNotFoundError:
            print("Ups! El archivo no existe")
            raise SystemExit("El archivo no existe, finalizando programa")
         
         data_in = input(texto_select)

         if data_in.upper() == "S":
            data_in = input("Teclea el ID del producto por favor")
            for i in PrepareOrder().convert_csv().convert_drinks():
                if i.id == data_in.upper():
                    print("seleccionado",i.id)
                    Pedido.add(i)

                    for i in Pedido.products:
                        print(i.describe())
                    data_in = input("Si quieres seleccionar otra bebida, pulsa 's'\n" \
                    "Si quieres ver más productos pulsa 'c'\nSi quieres finalizar la comanda pulsa 'f'")
                    if data_in.upper() == "S":
                        return Pedir.mostrar_drinks()
                    elif data_in.upper() == "C":
                        return Pedir.mostrar_sodas()
                    elif data_in.upper() == "F":
                        return Pedir.show_comanda()
                        
            print("Producto no encontrado o fuera de carta") 
            return Pedir.mostrar_drinks()

         elif data_in.upper() == "C":
             return Pedir.mostrar_sodas()
         elif data_in.upper() == "F":
             return Pedir.show_comanda()
             

    
     def mostrar_sodas():
         print("Pon un poco de gas en tu día")
         try:
            PrepareOrder().convert_csv().convert_sodas()
         except FileNotFoundError:
            print("Ups! El archivo no existe")
            raise SystemExit("El archivo no existe, finalizando programa")
         
         data_in = input(texto_select)

         if data_in.upper() == "S":
            data_in = input("Teclea el ID del producto por favor")
            for i in PrepareOrder().convert_csv().convert_sodas():
                if i.id == data_in.upper():
                    print("seleccionado",i.id)
                    Pedido.add(i)
                    
                    for i in Pedido.products:
                        print(i.describe())
                    data_in = input("Si quieres seleccionar otra soda, pulsa 's'\n" \
                    "Si quieres volver a ver todos los productos pulsa 'c'\nSi quieres finalizar la comanda pulsa 'f'")
                    if data_in.upper() == "S":
                        return Pedir.mostrar_soda()
                    elif data_in.upper() == "C":
                        return Pedir.mostrar_hamburguesas()
                    elif data_in.upper() == "F":
                        return Pedir.show_comanda()
                        
            
         elif data_in.upper() == "C":
             return Pedir.mostrar_hamburguesas()
         elif data_in.upper() == "F":
             return Pedir.show_comanda()
             

    
     def show_comanda():
         
         Pedido.show()
         #CSVFileManager.write()



Comanda.saludo()

cajero = Comanda.cajero_dni()

cliente = Comanda.cliente_dni(cajero)

Pedido = Order(cajero, cliente) 

Pedir.mostrar_hamburguesas()








