from figuras.circulo import Circulo
from figuras.triangulo import Triangulo

def menuPrincipal():
    while True:
        print("\n\n:: MENÚ FIGURAS ::")
        print("1.- Calcular área de un Círculo")
        print("2.- Calcular área de un Triángulo")
        print("3.- Salir")

        try:
            op = int(input("Elija la opción deseada: "))
        except ValueError:
            print("Ingrese un número válido.")
            continue

        match op:
            case 1:
                print("\n--- CÍRCULO ---")
                color = input("Ingrese el color: ")
                radio = float(input("Ingrese el radio: "))

                circulo = Circulo("Círculo", color, radio)
                print()
                circulo.mostrar_datos()

            case 2:
                print("\n--- TRIÁNGULO ---")
                color = input("Ingrese el color: ")
                base = float(input("Ingrese la base: "))
                altura = float(input("Ingrese la altura: "))

                triangulo = Triangulo("Triángulo", color, base, altura)
                print()
                triangulo.mostrar_datos()

            case 3:
                print("Hasta pronto 👋")
                break

            case _:
                print("Opción no válida")
