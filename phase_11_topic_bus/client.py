# client.py

import socket
from typing import Any, Dict

from logger_config import get_logger
from protocol import (
    recv_message,
    send_message,
)


class Client:
    """
    A client class to communicate with a server using the protocol.
    """

    def __init__(
        self,
        host: str = "127.0.0.1",
        port: int = 10000,
    ) -> None:
        self.logger = get_logger(self.__class__.__name__)
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.connect((host, port))
        self.connected = True
        self.logger.info("Connected to %s:%s", host, port,)

    def _handle_disconnect(
        self,
        ex: Exception,
    ) -> None:
        if self.connected:
            self.logger.error("Server disconnected: %s", ex,)
        self.connected = False
        try:
            self.sock.close()
        except Exception:
            pass
        raise SystemExit(1)

    def send(
        self,
        message: Dict[str, Any],
    ) -> Any:
        try:
            send_message(self.sock, message)
            return recv_message(self.sock)
        except (ConnectionError, ConnectionResetError, ConnectionAbortedError, OSError) as ex:
            self._handle_disconnect(ex)

    def receive(self) -> Any:
        try:
            return recv_message(self.sock)
        except (ConnectionError, ConnectionResetError, ConnectionAbortedError, OSError) as ex:
            self._handle_disconnect(ex)

    def subscribe(
        self,
        topic: str,
    ) -> Any:
        return self.send({"type": "subscribe", "topic": topic})
    def unsubscribe(
        self,
        topic: str,
    ) -> Any:
        return self.send({"type": "unsubscribe", "topic": topic})
    def publish(
        self,
        topic: str,
        payload: Any,
    ) -> Any:
        return self.send({"type": "publish", "topic": topic, "payload": payload})
    def topics(self) -> Any:
        return self.send({"type": "topics"})
    def subscriptions(self) -> Any:
        return self.send({"type": "subscriptions"})
    def close(self) -> None:
        if not self.connected:
            return
        try:
            send_message(self.sock, {"type": "quit"})
        except Exception:
            pass
        try:
            self.sock.close()
        except Exception:
            pass
        self.connected = False

    def __enter__(self) -> 'Client':
        return self

    def __exit__(
        self,
        exc_type,
        exc_val,
        exc_tb,
        ) -> None:
        self.close()

