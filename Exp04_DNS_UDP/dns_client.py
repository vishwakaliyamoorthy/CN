import socket

SERVER_ADDRESS = ("127.0.0.1", 20000)  # Must match dns_server.py

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client:
    while True:
        domain = input("Enter domain name (or 'exit'): ").strip()
        if domain.lower() == "exit":
            break
        client.sendto(domain.encode(), SERVER_ADDRESS)
        data, _ = client.recvfrom(1024)
        print(f"The IP for {domain}: {data.decode().strip()}")
