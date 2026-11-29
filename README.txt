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
