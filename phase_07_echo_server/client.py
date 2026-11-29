import socket

# Create a new socket object using the default socket type (IPv4, TCP)
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
print("Socket created")

# Connect to the server at IP address 127.0.0.1 on port 8888
sock.connect(("127.0.0.1", 8888))
print("Connected to server at 127.0.0.1 on port 8888")

while True:
    # Prompt the user to enter a message to send to the server
    data = input("> ")
    if data == "T":
        break
    # Send the message to the server
    sock.sendall(data.encode())
    print(f"Message sent to server: {data}")

    data = sock.recv(1024)
    if not data:
        print("Server disconnected")
        break
    print(f"Recevied from server: {data.decode()}")

    if data.decode() == "quit":
        break


# Close the socket to clean up resources
sock.close()
print("Socket closed")
