import socket
import threading

def handle_client(client_socket):
    print("Cliente conectado.\n")

    def recibir():
        while True:
            try:
                data = client_socket.recv(1024)
                if not data:
                    break

                mensaje = data.decode('utf-8')

                # Limpia la línea de input actual
                print(f"\r[Cliente] {mensaje}\n[Servidor] > ", end="")

            except:
                break

    threading.Thread(target=recibir, daemon=True).start()

    # Enviar mensajes
    while True:
        msg = input("[Servidor] > ")
        client_socket.send(msg.encode('utf-8'))
        if msg.lower() == "salir":
            break

    client_socket.close()
    print("Cliente desconectado.")

def start_server():
    host = 'localhost'
    port = 12345

    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind((host, port))
    server_socket.listen(1)

    print(f"Servidor iniciado en {host}:{port}")
    print("Esperando conexión...")

    client_socket, addr = server_socket.accept()
    print(f"Conectado con {addr}\n")

    handle_client(client_socket)

if __name__ == "__main__":
    start_server()
