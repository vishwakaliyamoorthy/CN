import socket
import threading

SERVER_HOST = "127.0.0.1"
SERVER_PORT = 20001  # Must match chat_server.py

def receive_messages(sock):
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                break
            print(f"\nOther client: {data.decode(errors='replace')}\nYou: ", end="", flush=True)
        except OSError:
            break

def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((SERVER_HOST, SERVER_PORT))
    print(f"Connected to {SERVER_HOST}:{SERVER_PORT}. Type 'exit' to leave.")
    threading.Thread(target=receive_messages, args=(client,), daemon=True).start()
    try:
        while True:
            message = input("You: ")
            if message.lower() == "exit":
                break
            client.sendall(message.encode())
    except (EOFError, OSError):
        pass
    finally:
        client.close()
        print("Disconnected from server.")

if __name__ == "__main__":
    start_client()
