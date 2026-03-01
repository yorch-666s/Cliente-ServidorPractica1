import socket
import threading

def manejar_cliente(cliente_socket, direccion):
    print(f"[+] Nueva conexión: {direccion}")
    
    while True:
        try:
            # Recibir el mensaje del cliente
            mensaje = cliente_socket.recv(1024)
            
            if not mensaje or mensaje.decode() == "salir":
                print(f"[-] Cliente {direccion} desconectado.")
                break
            
            #Separar el mensaje en sus tres partes 
            partes = mensaje.decode()
            partes = mensaje.split()
            if len(partes) != 3:
                cliente_socket.send("ERROR: Formato incorrecto. Use: NUM1 OP NUM2".encode())
                continue
            
            try:
                #Convertir números a float 
                n1 = float(partes[0])
                operacion = partes[1]
                n2 = float(partes[2])
                resultado = 0
                
                #Realizar el cálculo según la operación 
                if operacion == "+":
                    resultado = n1 + n2
                elif operacion == "-":
                    resultado = n1 - n2
                elif operacion == "*":
                    resultado = n1 * n2
                elif operacion == "/":
                    #división entre cero 
                    if n2 == 0:
                        cliente_socket.send("ERROR: División entre cero no permitida".encode())
                        continue
                    resultado = n1 / n2
                else:
                    cliente_socket.send("ERROR: Operación no válida (+, -, *, /)".encode())
                    continue
                
              
                respuesta = str(resultado)
                print(f"[{direccion}] Operación: {mensaje} = {respuesta}")
                cliente_socket.send(respuesta.encode())
                
            except ValueError:
                cliente_socket.send("ERROR: Los valores deben ser numéricos".encode())

        except Exception as e:
            print(f"Error con el cliente {direccion}: {e}")
            break
            
    cliente_socket.close()

# Configuración del servidor 
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.bind(("localhost", 5000))
servidor.listen(5)
print("Servidor de Calculadora esperando conexiones...")

while True:
    cliente_sock, direccion_cliente = servidor.accept()
    # Iniciar un hilo por cada cliente 
    hilo = threading.Thread(target=manejar_cliente, args=(cliente_sock, direccion_cliente))
    hilo.daemon = True
    hilo.start()