# client.py

import socket

from protocol import (
    recv_message,
    send_message,
)


class Client:
    def __init__(
        self,
        host="127.0.0.1",
        port=8888,
    ):

        self.sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM,
        )

        self.sock.connect((host, port))

        self.connected = True

    def _handle_disconnect(
        self,
        ex,
    ):

        if self.connected:
            print(f"\nServer disconnected: {ex}")

        self.connected = False

        try:
            self.sock.close()
        except Exception:
            pass

        raise SystemExit(1)

    def send(
        self,
        message,
    ):

        try:
            send_message(
                self.sock,
                message,
            )

            return recv_message(
                self.sock,
            )

        except (
            ConnectionError,
            ConnectionResetError,
            ConnectionAbortedError,
            OSError,
        ) as ex:
            self._handle_disconnect(ex)

    def receive(self):

        try:
            return recv_message(
                self.sock,
            )

        except (
            ConnectionError,
            ConnectionResetError,
            ConnectionAbortedError,
            OSError,
        ) as ex:
            self._handle_disconnect(ex)

    def subscribe(
        self,
        topic,
    ):

        return self.send(
            {
                "type": "subscribe",
                "topic": topic,
            }
        )

    def unsubscribe(
        self,
        topic,
    ):

        return self.send(
            {
                "type": "unsubscribe",
                "topic": topic,
            }
        )

    def publish(
        self,
        topic,
        payload,
    ):

        return self.send(
            {
                "type": "publish",
                "topic": topic,
                "payload": payload,
            }
        )

    def topics(self):

        return self.send(
            {
                "type": "topics",
            }
        )

    def subscriptions(self):

        return self.send(
            {
                "type": "subscriptions",
            }
        )

    def close(self):

        if not self.connected:
            return

        try:
            send_message(
                self.sock,
                {
                    "type": "quit",
                },
            )

        except Exception:
            pass

        try:
            self.sock.close()
        except Exception:
            pass

        self.connected = False

    def __enter__(self):
        return self

    def __exit__(
        self,
        exc_type,
        exc_val,
        exc_tb,
    ):
        self.close()
