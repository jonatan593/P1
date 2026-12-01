import socket #importo las herramientas para trabajar con sockets
conexion= socket.socket(socket.AF_INET, socket.SOCK_STREAM)
# crear un socket nuevo y lo guarda en la variable, 
conexion.settimeout(0.5)
# pone un limite de espera de 0.5 segundos para la conexion
codigo_respuesta= conexion.connect_ex(("127.0.0.1", 8080))
conexion.close

print("codigo de respuesta:",codigo_respuesta)
if(codigo_respuesta==0):
    print(" el puerto 8080 esta abierto")
else:   
    print(" el puerto 8080 esta cerrado")