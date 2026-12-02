import socket
import threading


class TCPServer:
    def __init__(self, host, port):
        self.host = host
        self.port = port
        self._message_handler = None

    def on_message(self, func):
        """
        Register a callback function.

        Usage:

        @server.on_message
        def handler(client_id, msg):
            ...
        """
        self._message_handler = func
        return func

    def handle_client(self, conn, addr):

        print(f"Client connected: {addr}")

        try:
            while True:
                data = conn.recv(1024)

                if not data:
                    break

                msg = data.decode()

                print(f"[{addr}] Received: {msg}")

                if self._message_handler:
                    response = self._message_handler(addr, msg)

                    if response is not None:
                        conn.sendall(str(response).encode())

                else:
                    conn.sendall(b"No handler registered")

                if msg.lower() == "quit":
                    break

        except ConnectionResetError:
            print(f"Connection reset by {addr}")

        finally:
            conn.close()
            print(f"Client disconnected: {addr}")

    def start(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.bind((self.host, self.port))
        sock.listen()

        print(f"Server listening on {self.host}:{self.port}")

        try:
            while True:
                conn, addr = sock.accept()
                threading.Thread(
                    target=self.handle_client, args=(conn, addr), daemon=True
                ).start()

        except KeyboardInterrupt:
            print("\nServer stopping...")

        finally:
            sock.close()


server = TCPServer("127.0.0.1", 8888)


@server.on_message
def handle(client_id, msg):

    print(f"Handler called for {msg.lower()} by {client_id}")

    if msg.lower() == "hello":
        return "Hello Client"

    if msg.lower() == "time":
        from datetime import datetime

        return datetime.now().strftime("%H:%M:%S")

    if msg.lower() == "quit":
        return "Goodbye"

    return f"Echo: {msg}"


if __name__ == "__main__":
    server.start()
