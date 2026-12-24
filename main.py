import os
import csv
import pandas as pd
import matplotlib.pyplot as plt

class Persona():
    def __init__(self, id, nombre, apellido, edad, email):
        self.id = id
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.email = email

    def guardar_csv(self, nombre_archivo="personas.csv"):
        # Verificamos si el archivo ya existe para no repetir los encabezados
        archivo_existe = os.path.isfile(nombre_archivo)

        # 'a' = append (agrega al final sin borrar lo anterior)
        # newline='' evita líneas en blanco extra en Windows
        with open(nombre_archivo, mode='a', encoding='utf-8', newline='') as archivo:
            escritor = csv.writer(archivo)

            # Si el archivo es nuevo, escribimos primero los títulos de las columnas
            if not archivo_existe:
                escritor.writerow(["Nombre", "Apellido", "Edad", "Email", "Identificacion"])

            # Escribimos los datos de esta persona
            escritor.writerow([self.nombre, self.apellido, self.edad, self.email, self.id])
        
        print(f"Datos guardados correctamente en {nombre_archivo}")

    def imprimir(self):
        print(f"Su nombre es {self.nombre} {self.apellido} su edad es de {self.edad} años y su correo es {self.email}, con id:{self.id}")




id = (int(input("Digite su numero de identificacion: ")))
nombre = input("Digite su nombre: ")
apellido = input("Digite su apellido: ")
edad = int(input("Digite su edad: "))
email = input("Digite su correo electronico: ") 

persona1 = Persona(id, nombre, apellido, edad, email)
persona1.guardar_csv()
print("*"*100)
persona1.imprimir()
print("*"*100)
print("DATA")
data = pd.read_csv("personas.csv")
print(data.head())
print("*"*100)
print("Grafico")
plt.bar(data["Nombre"], data["Edad"])
plt.show()

