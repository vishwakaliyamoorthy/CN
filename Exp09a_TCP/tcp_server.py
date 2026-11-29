import socket

SERVER_ADDRESS = ("127.0.0.1", 20002)  # Allocated free TCP port
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind(SERVER_ADDRESS)
    server.listen(1)
    print(f"TCP Server waiting on {SERVER_ADDRESS}...")
    client, address = server.accept()
    with client:
        print("Connected to:", address)
        data = client.recv(1024).decode(errors="replace")
        print("Message from Client:", data)
        client.sendall("Hello Client! Message received.".encode())
