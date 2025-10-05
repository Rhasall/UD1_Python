def saludo(nombre, ciudad):
    """Muestra un saludo personalizado incluyendo el nombre y la ciudad del usuario."""
    print(f"¡Hola, {nombre}! mola que seas de {ciudad}.")


if __name__ == "__main__":
    # Programa principal
    nombre_usuario = input("¿cual es tu nombre? ")
    ciudad_usuario = input("¿de donde vienes? ")

    saludo(nombre_usuario, ciudad_usuario)
