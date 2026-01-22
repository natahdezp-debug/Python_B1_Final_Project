import pandas as pd
import os
from datetime import datetime


class CSVFileManager:
   def __init__(self,path: str):
     self.path = path
   def read(self) -> str:
     return pd.read_csv(self.path)
   def write(self,dataFrame):    
     #caja_csv = dataFrame.cajero()
     #cliente_csv = dataFrame.cliente()
     #hora = datetime.now()
     #total = orders.order.
     
     # FALTA REVISAR 
     '''index False evita que se guarde el índice, evitando así una columna con el índice duplicado
     ya que en el panda ya se crea un índice'''
     if not os.path.exists("data/comandas.csv"):
        for i in dataFrame:
            i.to_csv("data/comandas.csv", index=False)
     else:
        dataFrame.to_csv("data/comandas.csv", mode='a', header=False, index=False)
       

        
   
  
