import socket

HOST = "127.0.0.1"
PORT = 5000


def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        try:
            s.connect((HOST, PORT))
        except ConnectionRefusedError:
            print(
                "No se pudo conectar con el servidor.")
            return

        print("Conectado al servidor. Escriba una tarea o 'salir' para terminar.")
        print("Comandos: SUMA a b | RESTA a b | MAYUS texto | TIEMPO\n")

        while True:
            tarea = input("> ")
            if tarea.lower() == "salir":
                break
            s.sendall(tarea.encode())
            data = s.recv(1024).decode()
            print("Respuesta:", data)


if __name__ == "__main__":
    main()
