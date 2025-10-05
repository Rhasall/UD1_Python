def formatear_datos():
    """
    Pide al usuario su nombre, un producto y el precio.
    Muestra el mensaje con los formatos f-string, .format() y print
    """

    # Pedir datos al usuario
    nombre = input("¿como te llamas? ")
    producto = input("¿que has comprado? ")
    precio = input("¿que costo? ")

    # 1. Usando f-string
    print(f"{nombre}, gracias por tu compra. El {producto} tiene un precio de {precio}€.")

    # 2. Usando .format()
    print("{}, gracias por tu compra. El {} tiene un precio de {}€.".format(nombre, producto, precio))

    # 3. Usando print con separador personalizado
    print(nombre, "gracias por tu compra. El", producto, "tiene un precio de", f"{precio}€", sep="-")

# Bloque principal
if __name__ == "__main__":
    formatear_datos()