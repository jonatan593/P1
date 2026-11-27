#Ingreso por teclado

#upper convierte todo a mayusculas, lower(), upper(), capitalize(), title(),
nombre= input("ingrese su nombre:").capitalize().strip()
edad= int(input("ingrese su edad:"))

precio= float(input("ingrese el precio:"))

#La f antes de las comillas permite insertar variables directamente
#en una cadena de texto, f(cadena formateada)
print(f"hola, {nombre}, tienes {edad} años")

#condiciones simples
if edad >= 18: 
        print("mayor de edad")
else:
        print("menor de edad")

# = asigna un valor, == compara 2 valores, :indica el inicio de un bloque de codigo, != diferente, >= mayor o igual, <= menor o igual

#estructuras repetitivas
for i in range(5):
    print(i)

for i in range(1,5):
        print(i)