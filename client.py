import socket
import threading

def start_client():
    host = 'localhost'
    port = 12345

    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((host, port))

    print(f"Conectado al servidor {host}:{port}\n")

    def recibir():
        while True:
            try:
                data = client_socket.recv(1024)
                if not data:
                    break

                mensaje = data.decode('utf-8')

                print(f"\r[Servidor] {mensaje}\n[Cliente] > ", end="")

            except:
                break

    threading.Thread(target=recibir, daemon=True).start()

    while True:
        msg = input("[Cliente] > ")
        client_socket.send(msg.encode('utf-8'))
        if msg.lower() == "salir":
            break

    client_socket.close()
    print("Desconectado del servidor.")

if __name__ == "__main__":
    start_client()
