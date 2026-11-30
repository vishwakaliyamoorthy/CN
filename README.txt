COMPUTER NETWORKS LAB - PYTHON PROGRAMS

Extracted and organized from the uploaded 69-page lab record. The programs are grouped by experiment.
Syntax/indentation issues visible in the record have been corrected so the Python files can run.

PORT ALLOCATION (based on the free-port scan you supplied)
TCP 20000: Experiment 3(a), Echo client/server
TCP 20001: Experiment 3(b), Chat server/clients
TCP 20002: Experiment 9(a), TCP client/server
TCP 20003: Experiment 10(a), HTTP server
TCP 20004: Experiment 10(b), FTP control connection
TCP 20010-20011: Experiment 10(b), FTP passive data ports
UDP 20000: Experiment 4, DNS simulation
UDP 20001: Experiment 9(b), UDP client/server

NOTE: TCP and UDP can use the same numeric port independently. Port availability was checked earlier, not reserved; another process may claim a port before you run it.

HOW TO RUN
1. Open this folder in VS Code or your file manager.
2. Open a terminal in the relevant experiment folder.
3. Start the server first, then run the client in a second terminal.
4. For packet capture, install Scapy: python3 -m pip install scapy. Run with sudo if packet capture permissions require it.
5. For FTP, install pyftpdlib: python3 -m pip install pyftpdlib. Keep sample.txt in the same folder as ftp_client.py.

SERVER/CLIENT RUN ORDER
Exp 3(a): python3 echo_server.py, then python3 echo_client.py
Exp 3(b): python3 chat_server.py, then run chat_client.py in two or more terminals
Exp 4: python3 dns_server.py, then python3 dns_client.py
Exp 9(a): python3 tcp_server.py, then python3 tcp_client.py
Exp 9(b): python3 udp_server.py, then python3 udp_client.py
Exp 10(a): python3 http_server.py, then browse to http://127.0.0.1:20003
Exp 10(b): python3 ftp_server.py, then python3 ftp_client.py

Experiment 2 connects to the remote HTTPS host info.cern.ch on TCP port 443. It is not a local server, so the local free-port list does not apply.
Experiment 1 contains Ubuntu terminal commands rather than a Python program.
Experiment 5 captures packets with Scapy; Wireshark can also be used separately with display filters such as tcp, udp, icmp, dns, http, ftp.



### Experiment 10(B) – Complete Execution

### First, understand these three things

* FTP Server: A computer or program that provides files to other computers.

* FTP Client: A program that connects to the server and uploads or downloads files.

* Wireshark: A tool used to capture and observe the communication between the FTP server and client.

Important: You don't need any temporary FTP server website. Your Python program itself creates the FTP server.

### Step 1: Create a folder

* Open VS Code.

* Click File → Open Folder.

* Create a new folder.

* Name it `CN_10B`.

### Step 2: Create three files

Inside the `CN_10B` folder, create these three files:

```text
CN_10B
   |
   |--- ftp_server.py
   |
   |--- ftp_client.py
   |
   |--- sample.txt
```

### Step 3: Install the required library

* Open VS Code.

* Click Terminal → New Terminal.

* Type this command:

```bash
python -m pip install pyftpdlib
```

4\. Press Enter.

Expected output:

```text
Successfully installed pyftpdlib
```

You only need to install this library once.

### Step 4: Write the FTP Server program

Open `ftp_server.py`.

Paste your FTP server program into it.

Use this corrected code:

```python
from pyftpdlib.authorizers import DummyAuthorizer
from pyftpdlib.handlers import FTPHandler
from pyftpdlib.servers import FTPServer

authorizer = DummyAuthorizer()

authorizer.add_user(
    "student",
    "12345",
    ".",
    perm="elradfmw"
)

handler = FTPHandler
handler.authorizer = authorizer
handler.passive_ports = range(30000, 30010)

server = FTPServer(("127.0.0.1", 2121), handler)

print("FTP Server running on port 2121")
server.serve_forever()
```

Save the file using `Ctrl + S`.

### Step 5: Run the FTP Server FIRST

In Terminal 1, type:

```bash
python ftp_server.py
```

Expected output:

```text
FTP Server running on port 2121
```

Server started

Important: Do not close this terminal. The server must keep running.

### Step 6: Create sample.txt

Open `sample.txt` and type:

```text
Welcome to Computer Networks Laboratory.
This is an FTP file transfer experiment.
File transfer is successful.
```

Save using `Ctrl + S`.

### Step 7: Write the FTP Client program

Open `ftp_client.py`.

Paste this code:

```python
from ftplib import FTP

ftp = FTP()

ftp.connect("127.0.0.1", 2121)

ftp.login("student", "12345")

print("Connected to FTP Server")
print("Login Successful")

print("\nFiles in FTP Server:")
ftp.retrlines("LIST")

with open("sample.txt", "rb") as file:
    ftp.storbinary("STOR uploaded.txt", file)

print("\nFile uploaded successfully")

with open("downloaded.txt", "wb") as file:
    ftp.retrbinary("RETR uploaded.txt", file.write)

print("File downloaded successfully")

ftp.quit()

print("FTP Connection Closed")
```

Save the file using `Ctrl + S`.

### Step 8: Run the FTP Client SECOND

Now, keep Terminal 1 running.

* Click Terminal → New Terminal.

* A second terminal will open.

* Type:

```bash
python ftp_client.py
```

Expected output:

```text
Connected to FTP Server
Login Successful

Files in FTP Server:

File uploaded successfully
File downloaded successfully
FTP Connection Closed
```

The `LIST` command will also display the available files.

File transfer successful

You should now see two additional files in your folder:

* `uploaded.txt`

* `downloaded.txt`

These files prove that the upload and download operations were successful.

### Step 9: Capture packets using Wireshark

Now we use Wireshark to observe the FTP communication.

* Open Wireshark.

* Select Npcap Loopback Adapter.

* Double-click it to start capturing.

* Go back to VS Code.

* Run the FTP client again in Terminal 2.

* Return to Wireshark.

* Click the red Stop button.

Why Loopback Adapter?

Your server IP address is `127.0.0.1`. This means the server and client communicate within the same laptop.

Therefore, we use the Npcap Loopback Adapter.

### Step 10: Apply Wireshark filters

First, enter:

```text
tcp.port == 2121
```

This displays the FTP control connection.

Next, enter:

```text
tcp.port == 2121 || (tcp.port >= 30000 && tcp.port <= 30009)
```

This helps display both control and passive data connections.

### Important FTP commands

| Command | Meaning               |
| ------- | --------------------- |
| USER    | Sends username        |
| PASS    | Sends password        |
| LIST    | Displays file list    |
| STOR    | Uploads a file        |
| RETR    | Downloads a file      |
| QUIT    | Closes the connection |

### Final execution checklist

Your practical progress

### 0/13

Create CN_10B folder

Create ftp_server.py

Create ftp_client.py

Create sample.txt

Install pyftpdlib

Run FTP Server in Terminal 1

Keep the server running

Open Terminal 2

Start Wireshark Loopback capture

Run FTP Client in Terminal 2

Stop Wireshark capture

Apply Wireshark filters

Verify uploaded.txt and downloaded.txt

Reset checklist

### Remember these two important points ❤️

* Terminal 1: FTP Server – Keep it running.

* Terminal 2: FTP Client – Run it after starting the server.

That's the complete execution process of Experiment 10(B).
