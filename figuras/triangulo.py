from figuras.figura import Figura

class Triangulo(Figura):

    def __init__(self):
        super().__init__()
        self.base = 0
        self.altura = 0

    def leer_datos_triangulo(self):
        self.leer_datos_figura()
        self.base = float(input("Ingrese la base: "))
        self.altura = float(input("Ingrese la altura: "))

    def calcular_area(self):
        return (self.base * self.altura) / 2

    def mostrar_datos(self):
        super().mostrar_datos()
        print(f"Base: {self.base}")
        print(f"Altura: {self.altura}")
        print(f"Área: {self.calcular_area()}")