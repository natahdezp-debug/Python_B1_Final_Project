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

Finalmente tendremos una clase principal que se llamará ‘PrepareOrder’ en la cual se deberá realizar una implementación 
que permita integrar los diferentes módulos empleados para leer los archivos en formato CSV y convertirlos en objetos. 
La implementación de esta clase es libre, es decir, no indicaremos las funciones que debe contener, pero la funcionalidad
de la clase debe permitir crear una opción de menú que permita buscar los clientes, los cajeros y los productos para finalmente crear una orden. 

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
#Write your code here
from users import *
from util import *
from orders import *
from datetime import datetime

class PrepareOrder:
        #Write your code here
        def __init__(self):
                self.order = Order(Cashier("", "", 0, "", 0), Customer("", "", 0, "", ""))

                self.readCSV()
                self.convertDataFrames()
        
        '''
        Esta funcion se encarga de pasar los archivos csv a Dataframe,
        para pasarlos despues a sus respectivas clases.
        '''
        def readCSV(self):
                self.cashiersDF = CSVFileManager("data/cashiers.csv").read()
                self.customersDF = CSVFileManager("data/customers.csv").read()
                self.drinksDF = CSVFileManager("data/drinks.csv").read()
                self.hamburgersDF = CSVFileManager("data/hamburgers.csv").read()
                self.happyMealDF = CSVFileManager("data/happyMeal.csv").read()
                self.sodasDF = CSVFileManager("data/sodas.csv").read()

        '''
        Esta funcion convierte los Dataframes creados por la funcion readCSV()
        a una clase, vease cajero, cliente o producto.
        Los productos en concreto se engloban todos en una sola lista para facilitar
        su manejo, pero mantienen sus clases especificas.
        '''
        def convertDataFrames(self):
                self.cashiers = CashierConverter().convert(self.cashiersDF)
                self.customers = CustomerConverter().convert(self.customersDF)

                self.products = []
                self.products += ProductConverter().convert(self.drinksDF)
                self.products += ProductConverter().convert(self.hamburgersDF)
                self.products += ProductConverter().convert(self.happyMealDF)
                self.products += ProductConverter().convert(self.sodasDF)

        '''
        Todo programa necesita una interfaz... Por desgracia no se como hacer
        una de escritorio por ahora, asi que toca hacer una pseudointerfaz
        que es de lo que se encarga esta funcion.

        Esta "interfaz" no solo sirve para navegar por las opciones, tambien
        sirve a modo de resumen de progreso, mostrando el cajero y cliente
        escogidos para el pedido, así como la cantidad de productos añadidos
        al pedido.

        La funcion usa un bucle indefinido que solo se rompera si el usuario lo
        pide o si el usuario finaliza su pedido, para que en caso de que el 
        usuario introduzca un mal valor, pueda volver a intentarlo sin tener
        que reiniciar el programa.
        '''
        def startProgram(self):
                # Mantengamos el bucle abierto indefinidamente.
                while True:
                        option = ""
                        
                        # Mostremos al usuario la presentacion y las opciones.
                        print(f"------------------------------------------------------")
                        print(f"Bienvenido!")
                        print(f"Para crear el pedido, introduce los siguientes elementos.")
                        print(f"\t0. Cerrar programa.")
                        
                        if self.order.cashier.dni == "":
                                print(f"\t1. Cajero: Ninguno.")
                        else: 
                                print(f"\t1. Cajero: {self.order.cashier.name}.")

                        if self.order.customer.dni == "":
                                print(f"\t2. Cliente: Ninguno.")
                        else: 
                                print(f"\t2. Cliente: {self.order.customer.name}.")

                        print(f"\t3. Productos:", len(self.order.products))
                        print(f"\t4. Finalizar pedido.")
                        print(f"------------------------------------------------------")
                        option = input(f"Que elemento quieres modificar? ")

                        # Que opcion ha escogido?
                        if option.strip() == "0":
                                # Vale, rompamos el bucle para cerrar el programa.
                                break
                        elif option.strip() == "1":
                                # Vale, pasemos al buscado de cajeros.
                                self.selectCashier()
                        elif option.strip() == "2":   
                                # Vale, pasemos al buscado de clientes.
                                self.selectCustomer()
                        elif option.strip() == "3":
                                # Vale, pasemos al menú de productos.
                                self.productsMenu()
                        elif option.strip() == "4":
                                # Aah, ya has terminado? Bien, pues crearé el pedido.
                                self.finishOrder()
                        else:
                                # Mmh, no reconozco esta opcion, avisaré al usuario.
                                print(f"\033[91mError: La opcion seleccionada no existe.\033[00m")
                                input(f"Presione \"Enter\" para continuar...")
        
        '''
        Esta funcion sirve como interfaz para elegir el cajero asignado
        al pedido.

        Para ello la funcion muestra una lista con los cajeros disponibles
        y pide que introduzcas el DNI del cajero escogido.

        Al darle el DNI, mirará la lista para ver si coincide con alguno
        presente en la base de datos, en caso afirmativo le dara ese cajero
        a la variable "order" y te devolverá al menú principal.

        La funcion usa un bucle indefinido que solo se rompera si el usuario lo
        pide o si el usuario logra selecciona un cajero, para que en caso
        de que el usuario introduzca un mal valor, pueda volver a intentarlo
        sin tener que reiniciar el programa.
        '''
        def selectCashier(self):
                # Mantengamos el bucle abierto indefinidamente.
                while True:
                        print(f"------------------------------------------------------")
                        # Mostremos los cajeros en pantalla para que sepan las opciones disponibles.
                        for cashier in self.cashiers:
                                print(cashier.describe())
                        print(f"------------------------------------------------------")
                        dni = input(f"\nIntroduzca el DNI del cajero (Dejelo vacio para cancelar): ")

                        # El dni no está vacio?
                        if dni != "":
                                # Si, bien, abramos un espacio para el cajero.
                                output = Cashier("", "", 0 , 0, 0)

                                # Miraremos uno por uno cada cajero para comparar DNIs
                                for cashier in self.cashiers:
                                        # Coincide?
                                        if str(cashier.dni).lower() == dni.strip().lower():
                                                # Si, guardemoslo.
                                                output = cashier
                                                # Ya tenemos lo que necesitamos, dejemos de mirar cajeros.
                                                break

                                # El DNI guardado no esta vacio?
                                if output.dni != "":
                                        # Si, vale, mandemoslo de vuelta al menú principal.
                                        self.order.cashier = output
                                        break
                                else:
                                        # No, parece que no existe este DNI en la base de datos,
                                        # digamoslo al usuario.
                                        print("\033[91mError: El DNI introducido no está en la base de datos.\033[00m")
                                        input(f"Presione \"Enter\" para continuar...")
                        else:
                                # El DNI esta vacio, eso quiere decir que el usuario
                                # quiere cancelar el proceso, devolvamoslo al 
                                # menu principal
                                break

        '''
        Esta funcion sirve como interfaz para elegir el cliente asignado
        al pedido.

        Para ello la funcion muestra una lista con los clientes disponibles
        y pide que introduzcas el DNI del cliente escogido.

        Al darle el DNI, mirará la lista para ver si coincide con alguno
        presente en la base de datos, en caso afirmativo le dara ese cliente
        a la variable "order" y te devolverá al menú principal.

        La funcion usa un bucle indefinido que solo se rompera si el usuario lo
        pide o si el usuario logra selecciona un cliente, para que en caso
        de que el usuario introduzca un mal valor, pueda volver a intentarlo
        sin tener que reiniciar el programa.
        '''
        def selectCustomer(self):
                # Mantengamos el bucle abierto indefinidamente.
                while True:
                        print(f"------------------------------------------------------")
                        # Mostremos los clientes en pantalla para que sepan las opciones disponibles.
                        for customer in self.customers:
                                print(customer.describe())
                        print(f"------------------------------------------------------")
                        dni = input(f"\nIntroduzca el DNI del cliente (Dejelo vacio para cancelar): ")

                        # El dni no está vacio?
                        if dni != "":
                                # Si, bien, abramos un espacio para el cliente.
                                output = Customer("", "", 0 , 0, 0)

                                # Miraremos uno por uno cada cajero para comparar DNIs
                                for customer in self.customers:
                                        # Coincide?
                                        if str(customer.dni).lower() == dni.strip().lower():
                                                # Si, guardemoslo.
                                                output = customer
                                                # Ya tenemos lo que necesitamos, dejemos de mirar cajeros.
                                                break

                                # El DNI guardado no esta vacio?
                                if output.dni != "":
                                        # Si, vale, mandemoslo de vuelta al menú principal.
                                        self.order.customer = output
                                        break
                                else:
                                        # No, parece que no existe este DNI en la base de datos,
                                        # digamoslo al usuario.
                                        print("\033[91mError: El DNI introducido no está en la base de datos.\033[00m")
                                        input(f"Presione \"Enter\" para continuar...")
                        else:
                                # El DNI esta vacio, eso quiere decir que el usuario
                                # quiere cancelar el proceso, devolvamoslo al 
                                # menu principal
                                break
        
        '''
        Esta funcion se trata de otra interfaz, en este caso para gestionar los productos,
        permitiendo ver la lista, añadir productos o eliminarlos de la lista.

        La funcion usa un bucle indefinido que solo se rompera si el usuario lo
        pide, para que en caso de que el usuario introduzca un mal valor, pueda 
        volver a intentarlo sin tener que reiniciar el programa.
        '''
        def productsMenu(self):
                # Mantengamos el bucle abierto indefinidamente.
                while True:
                        # Mostremos al usuario la presentacion y las opciones.
                        print(f"------------------------------------------------------")
                        print(f"Actualmente hay {len(self.order.products)} productos en la lista.")
                        print(f"Tiene las siguientes opciones:")
                        print(f"\t0. Volver al menú principal.")
                        print(f"\t1. Ver productos de la lista.")
                        print(f"\t2. Añadir productos.")
                        print(f"\t3. Eliminar productos.")
                        option = input(f"Que quieres hacer? ")

                        # Que opcion ha escogido?
                        if option.strip() == "0":
                                # Vale, rompamos el bucle para volver al menú principal.
                                break
                        elif option.strip() == "1":
                                # Vale, mostremos la lista de productos del pedido.
                                self.listProducts()
                        elif option.strip() == "2":
                                # Vale, vayamos al selector de productos.
                                self.addProduct()
                        elif option.strip() == "3":
                                # Vale, vayamos al eliminador de productos.
                                self.rmProduct()

        '''
        Est funcion no tiene mucho misterio, simplemente lista los productos
        que hay en el pedido para que puedas verlos.
        '''
        def listProducts(self):
                print(f"------------------------------------------------------")
                # La lista tiene productos?
                if len(self.order.products) > 0:
                        # Si, listemoslos.
                        for product in self.order.products:
                                print(product.describe())
                else:
                        # No, avisemos al respecto.
                        print(f"No hay ningun producto en el pedido.")
                print(f"------------------------------------------------------")
                if len(self.order.products) > 0:
                        print(f"Precio total: {self.order.calculateTotal()}")
                        print(f"------------------------------------------------------")
                input(f"Presione \"Enter\" para continuar...")


        '''
        Esta funcion sirve para seleccionar un producto que añadir a la lista del pedido,
        para ello muestra todos los productos disponibles en pantalla y te pide que
        introduzcas el ID del producto deseado.

        En caso de haber escogido uno valido, te pedirá introducir la cantidad deseada.

        Una vez tenga estos dos datos, el mismo sistema se encarga de añadirlo a la lista.

        Funciona usando dos bucles cerrados:
                1. Para mayor comodidad del usuario, este bucle permite añadir una
                   cantidad indefinida de productos a la lista. Tambien sirve para
                   que, en caso de fallo, puedas volver inmediatemente al mismo menú 
                   para un segundo intento. Para romperlo basta con dejar vacio el ID.
                2. Esta puesto para que, en caso de fallo, puedas volver inmediatemente 
                   al mismo menú para un segundo intento. Para romperlo basta con
                   introducir un valor valido.
        '''
        def addProduct(self):
                # Mantengamos el bucle abierto indefinidamente.
                while True:
                        print(f"------------------------------------------------------")
                        # Mostremos el catalogo.
                        for product in self.products:
                                print(product.describe())
                        print(f"------------------------------------------------------")
                        # Pidamos el ID del producto.
                        idProduct = input(f"Introduzca el ID del producto (Dejelo vacio para cancelar): ")
                        
                        # El ID del producto esta vacio?
                        if idProduct == "":
                                # Si, vale, volvamos al menú de productos.
                                break
                        else:
                                # No, vale, comparemoslo uno por uno con los del catalogo.
                                for product in self.products:
                                        # Coincide?
                                        if str(product.id).lower() == idProduct.strip().lower():
                                                # Si, vale, guardemoslo
                                                output = product
                                                # Ya tenemos el producto, dejemos de mirar el catalogo.
                                                break

                                # El ID del producto guardado está vacio?
                                if output.id == "":
                                        # Si, parece que no estaba en la base de datos, avisemos al usuario.
                                        print("\033[91mError: El ID introducido no está en la base de datos.\033[00m")
                                        input(f"Presione \"Enter\" para continuar...")
                                else:
                                        # No, vale, abramos otro bucle indefinido.
                                        while True:
                                                # Pidamos la cantidad que quiere.
                                                quantity = input(f"Introduzca la cantidad deseada: ")

                                                # La cantidad es numerica?
                                                if quantity.isnumeric() == False:
                                                        # No, avisemos al usuario.
                                                        print(f"\033[91mError: El valor introducido no es numerico.\033[00m")
                                                        input(f"Presione \"Enter\" para continuar...")
                                                else:
                                                        # Si, vale, añadamos este producto esta cantidad de veces.
                                                        for i in range(int(quantity)):
                                                                self.order.add(output)
                                                        # Hemos terminado con este, salgamos de este bucle.
                                                        break
        
        '''
        Un añadido personal por cuestiones de gestion.

        Pongamos que añades mal un ID y terminas con 5 hamburguesas del tipo equivocado.

        Pues para eso esta esa funcion, para poder eliminar un producto en caso de que
        sea necesario.

        Para ello el sistema te lista los productos añadidos y les asigna un numero,
        para elegir basta con introducir el numero asignado.

        Funciona con un bucle indefinido, lo que permite eliminar una cantidad indefinida
        de productos sin salir de la funcion, pudiendo romperlo dejando el input en blanco.
        '''
        def rmProduct(self):
                # Mantengamos el bucle abierto indefinidamente.
                while True:
                        print(f"------------------------------------------------------")
                        # No hay productos en el pedido?
                        if len(self.order.products) == 0:
                                # Si, avisemos al usuario.
                                print(f"No hay productos en el pedido.")
                        else:
                                #No, listemos los productos del pedido.
                                for i in range(len(self.order.products)):
                                        print(f"{i + 1}: {self.order.products[i].describe()}")
                        print(f"------------------------------------------------------")

                        # No hay productos en el pedido?
                        if len(self.order.products) == 0:
                                # Si, entonces no hay razón para pedir ID.
                                input(f"Presione \"Enter\" para continuar...")
                                # Nada que hacer aqui, rompamos el bucle y volvamos al menu de productos.
                                break
                        else:
                                # No, vale, pidamos el numero del producto
                                num = input(f"Introduzca el numero del producto (Dejelo vacio para cancelar): ")

                                # El input esta vacio?
                                if num == "":
                                        # Si, rompamos el bucle y volvamos al menu de productos.
                                        break
                                # No, entonces es numerico?
                                elif num.isnumeric() == False:
                                        # No, notifiquemoslo al usuario.
                                        print(f"\033[91mError: El valor introducido no es numerico.\033[00m")
                                        input(f"Presione \"Enter\" para continuar...")
                                else:
                                        # Si, eliminemos el producto del pedido.
                                        self.order.rm(int(num) - 1)

        def finishOrder(self):
                # Mmmh, deberia esta al loro por si veo errores.
                errors = 0
                errorOutput = "\033[91m"

                # El DNI del cajero está vacio?
                if self.order.cashier.dni == "":
                        # Si, anotemos este error.
                        errorOutput += "Error: No se ha asignido el valor \"Cajero\"." 
                        errors += 1

                # El DNI del cajero está vacio?
                if self.order.customer.dni == "":
                        # Si, anotemos este error.
                        # Hay otros errores anotados?
                        if errors > 0:
                                # Si, anotemoslo debajo.
                                errorOutput += "\n" 
                        errorOutput += "Error: No se ha asignido el valor \"Cliente\"." 
                        errors += 1

                # El DNI del cajero está vacio?
                if len(self.order.products) == 0:
                        # Si, anotemos este error.
                        # Hay otros errores anotados?
                        if errors > 0:
                                # Si, anotemoslo debajo.
                                errorOutput += "\n" 
                        errorOutput += "Error: La lista \"Productos\" no tiene valores." 
                        errors += 1

                errorOutput += "\033[00m" 

                # Hay errores?
                if errors == 0:
                        # No, vale, mostremos el producto.
                        self.order.show()

                        now = datetime.now()

                        # Mmmh, igual podria guardarlo en un csv...
                        data = [{
                                "cashierDNI": self.order.cashier.dni,
                                "customerDNI": self.order.customer.dni,
                                "sellDateTime": now.strftime("%d-%m-%Y %H:%M"),
                                "total": self.order.calculateTotal()
                                }]
                        
                        # Guardemoslo en order.csv.
                        CSVFileManager("data/order.csv").write(pd.DataFrame(data))

                        # Ya he terminado, cerremos el programa.
                        exit()
                else:
                        # Si, notifiquemoslo al usuario.
                        print(f"{errorOutput}")
                        input(f"Presione \"Enter\" para continuar...")

PrepareOrder().startProgram()