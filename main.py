from clases.areas import Areas

def main():
    calc = Areas()

    print("=== Calculadora de Áreas ===")
    print("Opciones: circulo (opcion nueva), rectangulo, cuadrado")
    figura = input("Elige una figura: ").lower()

    calc.leer_datos(figura)
    calc.mostrar_resultado(figura)

if __name__ == "__main__":
    main()
