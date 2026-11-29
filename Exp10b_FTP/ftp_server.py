# Install dependency first: python3 -m pip install pyftpdlib
from pyftpdlib.authorizers import DummyAuthorizer
from pyftpdlib.handlers import FTPHandler
from pyftpdlib.servers import FTPServer

HOST = "127.0.0.1"
CONTROL_PORT = 20004  # Allocated free TCP port

# FTP server uses the current folder as its shared directory.
authorizer = DummyAuthorizer()
authorizer.add_user("student", "12345", ".", perm="elradfmw")
handler = FTPHandler
handler.authorizer = authorizer
# Two free passive data ports from the supplied list.
handler.passive_ports = range(20010, 20012)
server = FTPServer((HOST, CONTROL_PORT), handler)
print(f"FTP Server running on {HOST}:{CONTROL_PORT}")
print("Login: student / 12345")
server.serve_forever()
