import socket
import threading
import queue
import time

HOST = "0.0.0.0"
PORT = 5000
NUM_WORKERS = 3

task_queue = queue.Queue()


def handle_client(conn, addr):

    print(f"[+] Cliente conectado: {addr}")
    while True:
        data = conn.recv(1024).decode().strip()
        if not data:
            break
        print(f"Tarea recibida de {addr}: {data}")
        task_queue.put((conn, data))
    print(f"[-] Cliente desconectado: {addr}")
    conn.close()


def procesar_tarea(data):

    partes = data.split()
    comando = partes[0].upper() if partes else ""

    if comando == "SUMA" and len(partes) == 3:
        try:
            a, b = float(partes[1]), float(partes[2])
            return f"La suma de {a} + {b} es {a + b}"
        except ValueError:
            return "Error: valores no numéricos."

    elif comando == "RESTA" and len(partes) == 3:
        try:
            a, b = float(partes[1]), float(partes[2])
            return f"La resta de {a} - {b} es {a - b}"
        except ValueError:
            return "Error: valores no numéricos."

    elif comando == "MAYUS":
        texto = " ".join(partes[1:])
        return texto.upper()

    elif comando == "TIEMPO":
        return time.strftime("Hora actual: %H:%M:%S", time.localtime())

    else:
        return "Comando no reconocido. Use: SUMA, RESTA, MAYUS o TIEMPO."


def worker():
    """Toma tareas de la cola, las procesa y devuelve resultado."""
    while True:
        conn, data = task_queue.get()
        print(f"[Worker] Procesando tarea: {data}")
        time.sleep(1.5)
        result = procesar_tarea(data)
        try:
            conn.sendall(result.encode())
        except Exception:
            pass
        task_queue.task_done()


def main():

    for _ in range(NUM_WORKERS):
        threading.Thread(target=worker, daemon=True).start()

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print(f"Servidor escuchando en {HOST}:{PORT}")

        while True:
            conn, addr = s.accept()
            threading.Thread(target=handle_client, args=(
                conn, addr), daemon=True).start()


if __name__ == "__main__":
    main()
