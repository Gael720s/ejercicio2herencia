class Figura:
    def __init__(self):
        self.nombre = ""
        self.color = ""

    def leer_datos_figura(self):
        self.nombre = input("Ingrese el nombre de la figura: ")
        self.color = input("Ingrese el color: ")

    def mostrar_datos(self):
        print(f"Forma: {self.nombre}")
        print(f"Color: {self.color}")