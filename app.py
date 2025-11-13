def saludar(nombre):
    return f"¡Hola, {nombre}! Bienvenido al laboratorio de desarrollo real."

def main():
    usuario = input("Ingresa tu nombre: ")
    print(saludar(usuario))

if __name__ == "__main__":
    main()