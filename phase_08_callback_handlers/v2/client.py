import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect(("127.0.0.1", 8888))

print("Connected to 127.0.0.1:8888")

try:
    while True:
        message = input("> ")
        sock.sendall(message.encode())
        data = sock.recv(1024)

        if not data:
            print("Server disconnected")
            break

        response = data.decode()
        print(f"Server: {response}")

        if message.lower() == "quit":
            break

finally:
    sock.close()

    print("Socket closed")
