import logging
import socket

# Set up logging configuration
logging.basicConfig(level=logging.INFO)

# Create a new socket object using the default socket type (IPv4, TCP)
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
logging.info("Socket created")  # noqa: LOG015

# Connect to the server at IP address 127.0.0.1 on port 8888
sock.connect(("127.0.0.1", 8888))
logging.info("Connected to server at 127.0.0.1 on port 8888")  # noqa: LOG015

# Send a byte string "hello world" to the server
sock.sendall(b"hello")
logging.info("Message sent to server")  # noqa: LOG015

response = sock.recv(1024)
logging.info(f"Response received from server: {response.decode()}")

# Close the socket to clean up resources
sock.close()
logging.info("Socket closed")  # noqa: LOG015
