import socket

SERVER_ADDRESS = ("127.0.0.1", 20001)  # Must match udp_server.py
with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client:
    client.sendto("Hello UDP Server!".encode(), SERVER_ADDRESS)
    print("Message sent to UDP Server")
    data, address = client.recvfrom(1024)
    print("Response from Server:", data.decode(errors="replace"))
