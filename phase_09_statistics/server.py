import socket
import threading
from statistics import Statistics

from protocol import (
    recv_message,
    send_message,
)


class Server:
    def __init__(
        self,
        host="127.0.0.1",
        port=8888,
    ):
        self.host = host
        self.port = port

        self.command_handlers = {}
        self.command_help = {}

        self.stats = Statistics()

    def command(
        self,
        name,
        help_text="",
    ):
        def decorator(func):
            self.command_handlers[name.lower()] = func
            self.command_help[name.lower()] = help_text
            return func

        return decorator

    def execute_command(
        self,
        client_id,
        message,
    ):

        parts = message.split()

        if not parts:
            return "Empty command"

        cmd = parts[0].lower()
        args = parts[1:]

        handler = self.command_handlers.get(cmd)

        if handler is None:
            return f"Unknown command: {cmd}"

        try:
            return handler(client_id, *args)

        except TypeError as ex:
            return f"Invalid arguments: {ex}"

        except Exception as ex:
            return f"Command error: {ex}"

    def handle_client(
        self,
        conn,
        addr,
    ):

        client_id = f"{addr[0]}:{addr[1]}"

        self.stats.connect(client_id)

        print(f"Connected by {client_id}")

        try:
            while True:
                message = recv_message(conn)
                self.stats.record_message(client_id)

                if message.lower() == "quit":
                    send_message(conn, "Goodbye")
                    break

                response = self.execute_command(
                    client_id,
                    message,
                )

                send_message(conn, response)

        except ConnectionResetError:
            print(f"{client_id} reset connection")

        except BrokenPipeError:
            print(f"{client_id} disconnected")

        except Exception as ex:
            print(f"Unexpected error for {client_id}: {ex}")

        finally:
            self.stats.disconnect(client_id)

            conn.close()

            print(f"Connection closed: {client_id}")

    def run(self):

        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM,
        )
        sock.setsockopt(
            socket.SOL_SOCKET,
            socket.SO_REUSEADDR,
            1,
        )
        sock.bind(
            (
                self.host,
                self.port,
            )
        )
        sock.listen()

        print(f"Serving on {self.host}:{self.port}")
        threading.Thread(
            target=self.stats.reporter,
            daemon=True,
        ).start()
        while True:
            conn, addr = sock.accept()

            threading.Thread(
                target=self.handle_client,
                args=(conn, addr),
                daemon=True,
            ).start()
