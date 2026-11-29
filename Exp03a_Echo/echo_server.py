import socket

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 20000  # Allocated free TCP port

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((SERVER_HOST, SERVER_PORT))
    server_socket.listen(5)
    print(f"[*] Echo server listening on {SERVER_HOST}:{SERVER_PORT}")

    while True:
        client_socket, client_address = server_socket.accept()
        with client_socket:
            print(f"[*] Connected: {client_address}")
            data = client_socket.recv(1024)
            if data:
                print("Received:", data.decode(errors="replace"))
                client_socket.sendall(data)
