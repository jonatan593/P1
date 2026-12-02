#convertir un texto en numero sin que el programa se caiga o finalice
#try:
    #numero_favorito = int(texto_ingresado)
    #print("tu numero favorito multiplicado por 2 es:", numero_favorito * 2)
#except ValueError:
    #print("Esto no es un numero entero. Ejemplo valido 7")

    #repartir cuenta entre amigos 
#try:
 #       total_cuenta = float(input("total de la cuenta en dolares: "))
  #      numero_amigos = int(input("entre cuantas personas se divide la cuenta? "))
   #     pago_por_persona=total_cuenta/numero_amigos
    #    print("Cada persona paga:",round(pago_por_persona, 2),"dolares")
#except ValueError:
#       print("Error: Por favor ingrese solo numeros(usa punto para decimales)")
#except ZeroDivisionError:
#        print("Error: No se puede dividir la cuenta entre 0 personas")

#registro de notas
#try:
#    nota_estudiante = float(input("Ingrese la nota del estudiante: (0 a 10): "))

#except ValueError as detalle_error:
#    print("la nota debe ser un numero")
#    print("detalle tecnico:", detalle_error)
#else:
#    if nota_estudiante < 0 or nota_estudiante > 10:
#        print("la nota debe estar entre 0 y 10")
#    elif nota_estudiante >= 7:

#print("la nota ingresada es:", nota_estudiante, " - aprobado")
#    else:
#        print("la nota ingresada es:", nota_estudiante, " - reprobado")
#finally:
#        print("fin del programa")
    
#pedir la edad hasta se sea valida
while True:
    try:
        edad_usuario = int(input("Ingrese su edad: "))
        if edad_usuario < 0 or edad_usuario > 120:
            print("Edad no real. La edad debe estar entre 0 y 120.")
        else:
            break  # dato es correcto, salir del bucle
    except ValueError:
        print("Escribe solo números enteros. Intenta de nuevo.")
        print("Gracias, registrarse", edad_usuario, "años")