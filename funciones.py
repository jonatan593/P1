#funciones
#def mostrar_menu():
#    print("1. registrar usuarios")
#    print("2. consultar usuarios")
#    print("3. eliminar usuarios")
#    print("4. salir")
#    mostrar_menu()

# def ingresar_numero():
#     while True:
#         try:
#             numero= int(input("insfrese numero:"))
#             print("numero ingresado es:", numero)
#         except ValueError:
#             print("Error: Debe ingresar un numero entero. Intenta otra vez")
#             ingresar_numero()

# def calcular_promedio(nota1, nota2, nota3 ):
#     try:
    
#         nota1 = float(nota1)
#         nota2 = float(nota2)
#         nota3 = float(nota3)
#         promedio = (nota1 + nota2 + nota3) / 3
#         print(f"promedio:{promedio:.2f}")
#         if promedio >= 7: 
#             print("Aprobado")
#         else:
#             print("Reprobado")
#     except ValueError:
#         print("Error: Debe ingresar un numero. Intenta otra vez")
# def verificar_puertos(puertos):
#     try:
#         for puerto in puertos:
#             puerto = int(puerto)  # Convierte el valor a entero; '=' asigna y '==' compara
#             if puerto == 22:
#                 print(puerto, "SSH")
#             elif puerto == 80:
#                 print(puerto, "HTTP")
#             elif puerto == 443:
#                 print(puerto, "HTTPS")
#             elif puerto < 0 or puerto > 65535:
#                 print(puerto, "Puerto fuera de rango")
#             else:
#                 print(puerto, "Otro puerto")
#     except ValueError:
#         print("Error: Debe ser numerico")


# verificar_puertos([22, 80, 443, 8080, 9000])
 #USO DEL RETURN
# def calcular_total(precio, cantidad):
#     try:
#         precio = float(precio)
#         cantidad = int(cantidad)
#         subtotal = precio * cantidad
#         iva = subtotal * 0.15
#         total = subtotal + iva
#         return total
#     except ValueError:
#         return None


# resultado = calcular_total(100, 2)
# if resultado is not None:
#     print("El total a pagar es:", resultado)
# else:
#     print("Error al calcular el total")


#RETORNAR MULTIPLES VALORES
def operaciones(numero1, numero2):
    suma= numero1 + numero2
    resta= numero1 - numero2
    multiplicacion= numero1 * numero2
    return suma, resta, multiplicacion

suma, resta, multiplicacion = operaciones(10, 5)
print(suma)
print(resta)
print(multiplicacion)
 





            