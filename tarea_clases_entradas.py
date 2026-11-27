# pedir el nombre como texto
nombre = input("ingrese su nombre:")

# try intenta ejecutar el codigo sin que se caiga el programa
try:
    edad = int(input("ingrese su edad:"))
    precio = float(input("ingrese el precio:"))
    print("hola", nombre)
    print("tu edad es de ", edad, "años")
except:
    # si el usuario escribe texto en edad o precio, muestra este aviso en vez de dar error
    print("Error: ingrese solo numeros en edad y precio")