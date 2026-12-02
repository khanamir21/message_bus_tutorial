import socket

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect(("127.0.0.1", 8888))

print("Connected to 127.0.0.1:8888")

try:
    while True:
        message = input("> ")
        sock.sendall(f"{message}\n".encode())

        response = ""

        while True:
            data = sock.recv(1024)

            if not data:
                break

            response += data.decode()

            if "\n" in response:
                break

        response.strip()

        if not response:
            print("Server disconnected")
            break

        print(f"Server: {response}")

        if message.lower() == "quit":
            break

finally:
    sock.close()

    print("Socket closed")
