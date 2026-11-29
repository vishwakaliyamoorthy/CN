import socket

SERVER_ADDRESS = ("127.0.0.1", 20001)  # Allocated free UDP port
with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server:
    server.bind(SERVER_ADDRESS)
    print(f"UDP Server waiting on {SERVER_ADDRESS}...")
    data, address = server.recvfrom(1024)
    print("Message from Client:", data.decode(errors="replace"))
    print("Client Address:", address)
    server.sendto("Hello Client! UDP message received.".encode(), address)
