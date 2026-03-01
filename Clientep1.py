import socket

cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.bind(("127.0.0.1", 5000))

print("--- Calculadora Distribuida ---")
print("Escribe 'salir' para terminar.\n")

while True:

    n1 = input("Primer número: ")
    if n1 == "salir": 
        print("cerrando conexion")
        break
    
    op = input("Operación (+, -, *, /): ")
    n2 = input("Segundo número: ")
    
    # el mensaje 
   
    mensaje = f"{n1} {op} {n2}"
    
    #Enviar al servidor
    cliente.send(mensaje.encode())
    
    #Recibir e imprimir respuesta
    respuesta = cliente.recv(1024).decode()
    print(f"\nResultado del servidor: {respuesta}\n")
    
    continuar = input("¿Desea realizar otra operación? (s/n): ")
    if continuar != 's':
        cliente.send("salir".encode())
        break

print("Conexión cerrada.")
cliente.close()