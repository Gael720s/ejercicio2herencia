from figuras.circulo import Circulo
from figuras.triangulo import Triangulo

def main():

    print("====== DATOS CÍRCULO ======")
    c = Circulo()
    c.leer_datos_circulo()   
    c.mostrar_datos()

    print("\n====== DATOS TRIÁNGULO ======")
    t = Triangulo()
    t.leer_datos_triangulo()
    t.mostrar_datos()


if __name__ == "__main__":
    main()