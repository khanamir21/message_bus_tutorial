import socket
import threading

from protocol import (
    recv_message,
    send_message,
)
from pubsub import PubSubBroker


class Server:
    def __init__(
        self,
        host="127.0.0.1",
        port=8888,
    ):
        self.host = host
        self.port = port

        self.broker = PubSubBroker()

    def handle_client(
        self,
        conn,
        addr,
    ):

        client_id = f"{addr[0]}:{addr[1]}"

        print(f"Connected: {client_id}")

        try:
            while True:
                message = recv_message(conn)

                parts = message.split()

                if not parts:
                    continue

                cmd = parts[0].lower()

                #
                # subscribe
                #

                if cmd == "subscribe":
                    if len(parts) != 2:
                        send_message(conn, "Usage: subscribe <channel>")
                        continue

                    channels = [c.strip() for c in parts[1].split(",")]

                    for channel in channels:
                        self.broker.subscribe(
                            channel,
                            client_id,
                            conn,
                        )

                    send_message(conn, f"Subscribed to {', '.join(channels)}")

                #
                # publish
                #

                elif cmd == "publish":
                    if len(parts) < 3:
                        send_message(conn, "Usage: publish <channel> <message>")
                        continue

                    channel = parts[1]

                    text = " ".join(parts[2:])

                    count = self.broker.publish(
                        channel,
                        text,
                        send_message,
                    )

                    send_message(conn, f"Published to {count} subscriber(s)")

                #
                # channels
                #

                elif cmd == "channels":
                    channels = self.broker.channels()

                    send_message(conn, "\n".join(channels))

                #
                # quit
                #

                elif cmd == "quit":
                    send_message(conn, "Goodbye")
                    break

                else:
                    send_message(conn, "Unknown command")

        finally:
            self.broker.remove_client(client_id)
            conn.close()
            print(f"Disconnected: {client_id}")

    def remove_client(self, client_id):
        with self.lock:
            for channel in self.subscribers.values():
                channel.pop(client_id, None)

    def run(self):

        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        sock.setsockopt(
            socket.SOL_SOCKET,
            socket.SO_REUSEADDR,
            1,
        )

        sock.bind((self.host, self.port))

        sock.listen()
        print("PHASE 10 PUBSUB SERVER")
        print(f"Serving on {self.host}:{self.port}")

        while True:
            conn, addr = sock.accept()

            threading.Thread(
                target=self.handle_client,
                args=(conn, addr),
                daemon=True,
            ).start()
