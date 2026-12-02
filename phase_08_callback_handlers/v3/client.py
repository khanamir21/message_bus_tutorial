import socket

from protocol import recv_message, send_message


class Client:
    def __init__(self, host="127.0.0.1", port=8888, timeout=None):

        self.host = host
        self.port = port

        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        if timeout is not None:
            self.sock.settimeout(timeout)

        self.sock.connect((host, port))

    def send(self, message):

        send_message(self.sock, message)

        return recv_message(self.sock)

    def close(self):

        try:
            send_message(self.sock, "quit")

        except Exception:
            pass

        self.sock.close()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()
