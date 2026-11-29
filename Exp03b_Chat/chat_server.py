import socket
import threading

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 20001  # Allocated free TCP port
clients = []
clients_lock = threading.Lock()

def handle_client(sock, address):
    print(f"[*] New connection from {address}")
    with clients_lock:
        clients.append(sock)
    try:
        while True:
            data = sock.recv(1024)
            if not data:
                break
            message = data.decode(errors="replace")
            print(f"[*] Received from {address}: {message}")
            with clients_lock:
                recipients = [client for client in clients if client is not sock]
            for client in recipients:
                try:
                    client.sendall(data)
                except OSError:
                    pass
    except OSError as error:
        print(f"Client error {address}: {error}")
    finally:
        with clients_lock:
            if sock in clients:
                clients.remove(sock)
        sock.close()
        print(f"[*] Connection from {address} closed")

def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((SERVER_HOST, SERVER_PORT))
        server.listen(5)
        print(f"[*] Chat server listening on {SERVER_HOST}:{SERVER_PORT}")
        while True:
            sock, address = server.accept()
            threading.Thread(target=handle_client, args=(sock, address), daemon=True).start()

if __name__ == "__main__":
    start_server()
