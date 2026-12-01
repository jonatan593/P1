#simulacion de puertos  
puertos=[22, 80, 443, 21, 3389, 8080]
#recorrer la lista de puertos 
print("lista de puertos")
for puerto in puertos:
    print("revisando puerto", puerto)

print("clasificar puertos")

for puerto in puertos:
    if puerto == 22:
        print(puerto, "SSH")
    elif puerto == 80 or puerto == 8080:
        print(puerto, "HTTP")
    elif puerto == 443:
        print(puerto, "HTTPS")
    elif puerto < 1024:
        print(puerto, "puerto reservado")
    else:
        print(puerto, "otro puerto")
            
    #los puertos menores que 1024 son puertos reservados: lo usan servicios conocidos del sistema
    # 0-1023: puertos conocidos 
    # 1024-49151: puertos utilizados por aplicaciones
    # 49152-65535: puertos dinamicos o privados, lo utilizan conexiones temporales o app particulares

    print("alerta de puertos")
reservados=0
for puerto in puertos:
        if puerto ==21 or puerto ==23:
            print("puerto inseguro", puerto)
            break
        if puerto < 1024:
            reservados +=1
        if puerto == 22:
                print(puerto, "SSH")
        elif puerto == 80 or puerto == 8080:
                print(puerto, "HTTP")
        elif puerto == 443:
                print(puerto, "HTTPS")  
        elif puerto < 1024:
                print(puerto, "puerto reservado")
        else:
                print(puerto, "no comun")

else:
                print("revision completa: sin puertos inseguros")
                print("puertos reservados:", reservados)
