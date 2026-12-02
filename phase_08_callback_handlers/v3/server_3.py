import socket
import threading
from time import sleep

from protocol import recv_message, send_message


class Server:
    def __init__(
        self,
        host="127.0.0.1",
        port=8888,
        debug=False,
        report_interval=5,
    ):
        self.host = host
        self.port = port
        self.debug = debug
        self.report_interval = report_interval
        self.command_help = {}

        self.total_messages = 0
        self.client_stats = {}

        self.command_handlers = {}

        self.stats_lock = threading.Lock()

    def command(self, name, help_text=""):
        """
        Register a command handler.

        Example:

        @server.command("hello")
        def hello(client_id):
            return "Hello"
        """

        def decorator(func):
            self.command_handlers[name.lower()] = func
            self.command_help[name.lower()] = help_text
            return func

        return decorator

    def stats_reporter(self):

        last_total = 0
        last_client_stats = {}

        while True:
            sleep(self.report_interval)

            with self.stats_lock:
                total_rate = (self.total_messages - last_total) / self.report_interval

                print("\n=== Throughput ===")

                print(
                    f"SERVER: "
                    f"{total_rate:,.2f} msg/sec "
                    f"| Clients: "
                    f"{len(self.client_stats)}"
                )

                for client_id in self.client_stats:
                    current = self.client_stats[client_id]
                    previous = last_client_stats.get(client_id, 0)
                    rate = (current - previous) / self.report_interval

                    print(f"{client_id}: {rate:,.2f} msg/sec")

                    last_client_stats[client_id] = current

                last_total = self.total_messages

    def execute_command(self, client_id, message):
        """
        Parse and execute command.
        """

        parts = message.split()

        if not parts:
            return "Empty command"

        command = parts[0].lower()
        args = parts[1:]

        print(f"[{client_id}] command='{command}' args={args}")
        handler = self.command_handlers.get(command)

        if handler is None:
            return f"Unknown command: {command}"

        try:
            return handler(client_id, *args)

        except TypeError as ex:
            return f"Invalid arguments: {ex}"

        except Exception as ex:
            return f"Command error: {ex}"

    def handle_client(self, conn, addr):

        client_id = f"{addr[0]}:{addr[1]}"

        print(f"Connected by {client_id}")

        with self.stats_lock:
            self.client_stats[client_id] = 0

        try:
            while True:
                message = recv_message(conn)

                if not message:
                    break

                with self.stats_lock:
                    self.total_messages += 1
                    self.client_stats[client_id] += 1

                if self.debug:
                    print(f"{client_id} -> {message}")

                if message.lower() == "quit":
                    send_message(conn, "Goodbye")
                    break

                response = self.execute_command(client_id, message)

                send_message(conn, response)

        except ConnectionResetError:
            print(f"{client_id} reset connection")

        except BrokenPipeError:
            print(f"{client_id} disconnected")

        except Exception as ex:
            print(f"Unexpected error for {client_id}: {ex}")

        finally:
            conn.close()

            with self.stats_lock:
                self.client_stats.pop(client_id, None)

            print(f"Connection closed: {client_id}")

    def run(self):

        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((self.host, self.port))
        server.listen()

        print(f"Serving on {self.host}:{self.port}")

        threading.Thread(target=self.stats_reporter, daemon=True).start()

        while True:
            conn, addr = server.accept()

            threading.Thread(
                target=self.handle_client,
                args=(conn, addr),
                daemon=True,
            ).start()
