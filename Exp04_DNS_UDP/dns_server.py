import socket

DNS_TABLE = {
    "www.google.com": "192.165.1.1",
    "www.youtube.com": "192.165.1.2",
}
SERVER_ADDRESS = ("127.0.0.1", 20000)  # Allocated free UDP port

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server:
    server.bind(SERVER_ADDRESS)
    print(f"Starting DNS simulation server on {SERVER_ADDRESS}")
    while True:
        data, address = server.recvfrom(1024)
        domain = data.decode().strip()
        print(f"{address} requested {domain}")
        ip = DNS_TABLE.get(domain, "Not Found!")
        server.sendto(ip.encode(), address)
