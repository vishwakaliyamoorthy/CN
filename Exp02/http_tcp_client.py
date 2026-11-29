import socket
import ssl

# HTTPS server details (remote service, not a local listening port)
HOST = "info.cern.ch"
PORT = 443

context = ssl.create_default_context()

with socket.create_connection((HOST, PORT), timeout=15) as tcp_socket:
    with context.wrap_socket(tcp_socket, server_hostname=HOST) as client:
        request = (
            f"GET / HTTP/1.1\r\n"
            f"Host: {HOST}\r\n"
            "User-Agent: Mozilla/5.0\r\n"
            "Accept: text/html\r\n"
            "Accept-Encoding: identity\r\n"
            "Connection: close\r\n\r\n"
        )
        client.sendall(request.encode())
        response = bytearray()
        while True:
            chunk = client.recv(4096)
            if not chunk:
                break
            response.extend(chunk)

raw = bytes(response)
header_end = raw.find(b"\r\n\r\n")
if header_end == -1:
    raise RuntimeError("Invalid HTTP response: header/body separator not found")
headers = raw[:header_end]
body = raw[header_end + 4:]
print("========== HTTP RESPONSE HEADERS ==========")
print(headers.decode(errors="replace"))

# Decode HTTP chunked transfer encoding, if used.
def decode_chunked(data):
    decoded = bytearray()
    while True:
        line_end = data.find(b"\r\n")
        if line_end < 0:
            break
        size_line = data[:line_end].split(b";", 1)[0]
        size = int(size_line.strip(), 16)
        data = data[line_end + 2:]
        if size == 0:
            break
        decoded.extend(data[:size])
        data = data[size + 2:]
    return bytes(decoded)

if b"transfer-encoding: chunked" in headers.lower():
    body = decode_chunked(body)

with open("downloaded_page.html", "wb") as file:
    file.write(body)
print("\nWeb page downloaded successfully.")
print("Saved as downloaded_page.html")
