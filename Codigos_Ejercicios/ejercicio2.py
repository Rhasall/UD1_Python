def saludar_usuario():
    """pide el nombre y la edad del usuario, y muestra un saludo"""
    
    # Solicitar el nombre del usuario
    nombre = input("¿como te llamas? ")

    # Solicitar la edad del usuario
    edad = input("¿cuantos años tienes? ")

    # Convertir la edad a número y calcular edad en 10 años
    edad = int(edad)
    edad_futura = edad + 10

    # Mostrar el saludo personalizado usando una f-string
    print(f"¡Hola, {nombre}! En 10 años tendras {edad_futura} años.")


# Ejecutar la función solo si el script se ejecuta directamente
if __name__ == "__main__":
    saludar_usuario()

