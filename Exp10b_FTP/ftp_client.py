from ftplib import FTP

HOST = "127.0.0.1"
PORT = 20004  # Must match ftp_server.py

ftp = FTP()
ftp.connect(HOST, PORT, timeout=10)
ftp.login("student", "12345")
print("Connected to FTP Server")
print("Login Successful")
print("\nFiles in FTP Server:")
ftp.retrlines("LIST")

# Upload sample.txt from this folder as uploaded.txt.
with open("sample.txt", "rb") as file:
    ftp.storbinary("STOR uploaded.txt", file)
print("\nFile uploaded successfully")

# Download the uploaded file.
with open("downloaded.txt", "wb") as file:
    ftp.retrbinary("RETR uploaded.txt", file.write)
print("File downloaded successfully")
ftp.quit()
print("FTP Connection Closed")
