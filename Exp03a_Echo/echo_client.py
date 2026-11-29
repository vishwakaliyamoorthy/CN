import socket

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 20000  # Must match echo_server.py

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
    client_socket.connect((SERVER_HOST, SERVER_PORT))
    message = input("Enter message to send: ")
    client_socket.sendall(message.encode())
    response = client_socket.recv(1024)
    print("[*] Response from server:", response.decode(errors="replace"))
