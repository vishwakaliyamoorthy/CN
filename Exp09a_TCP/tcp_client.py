import socket

SERVER_ADDRESS = ("127.0.0.1", 20002)  # Must match tcp_server.py
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect(SERVER_ADDRESS)
    client.sendall("Hello Server!".encode())
    print("Message sent to Server")
    response = client.recv(1024).decode(errors="replace")
    print("Response from Server:", response)
