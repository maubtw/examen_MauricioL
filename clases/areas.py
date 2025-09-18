import math

class Areas:
    def __init__(self):
        self.resultado = None

    def leer_datos(self, figura):
        if figura == "circulo":
            radio = float(input("Ingresa el radio del circulo actualizado"))
            self.resultado = math.pi * (radio ** 2)

        elif figura == "cuadrado":
            lado = float(input("Ingresa el lado del cuadrado: "))
            self.resultado = lado * lado

        elif figura == "rectangulo":
            base = float(input("Ingresa la base del rectangulo: "))
            altura = float(input("Ingresa la altura del rectangulo: "))
            self.resultado = base * altura

        elif figura == "triangulo":
            base = float(input("Ingresa la base del triangulo: "))
            altura = float(input("Ingresa la altura del triangulo: "))
            self.resultado = (base * altura) / 2
        else:
            print("⚠️ Figura no valida")
            self.resultado = None

    def mostrar_resultado(self, figura):
        if self.resultado is not None:
            print(f"El area del {figura} es: {self.resultado:.2f}")
