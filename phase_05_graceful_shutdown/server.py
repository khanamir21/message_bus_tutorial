# server.py
import socket

# Create a socket object using the socket module
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind the socket to a specific IP address and port
sock.bind(("127.0.0.1", 8888))

# Start listening for incoming connections
sock.listen(1)
print("Server is listening on 127.0.0.1:8888")

# Accept a connection from a client
conn, addr = sock.accept()
print(f"Connection established with {addr}")

while True:
    # Receive data from the client and send response
    data = conn.recv(1024)
    if not data:
        break
    print(f"Received data: {data.decode()}")
    if data.decode() == "quit":
        break

# Close the connection
conn.close()
print("Connection closed")
