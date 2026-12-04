# server.py

import socket
import threading

from logger_config import get_logger
from protocol import (
    recv_message,
    send_message,
)
from pubsub import PubSubBroker


class Server:
    def __init__(
        self,
        host="127.0.0.1",
        port=10000,
    ):
        self.host = host
        self.port = port

        self.broker = PubSubBroker()
        self.logger = get_logger(self.__class__.__name__)

    def handle_client(
        self,
        conn,
        addr,
    ):

        client_id = f"{addr[0]}:{addr[1]}"

        self.logger.info("Connected: %s", client_id,)

        try:
            while True:
                message = recv_message(conn)

                self.logger.debug("RECEIVED FROM %s: %s", client_id, message,)

                if not isinstance(
                    message,
                    dict,
                ):
                    send_message(
                        conn,
                        {
                            "type": "error",
                            "message": "Message must be JSON",
                        },
                    )
                    continue

                msg_type = message.get("type")

                #
                # SUBSCRIBE
                #
                if msg_type == "subscribe":
                    topic = message.get("topic")

                    if not topic:
                        send_message(
                            conn,
                            {
                                "type": "error",
                                "message": "Missing topic",
                            },
                        )

                        continue

                    self.broker.subscribe(
                        topic,
                        client_id,
                        conn,
                    )

                    send_message(
                        conn,
                        {
                            "type": "response",
                            "status": "ok",
                            "message": f"Subscribed to {topic}",
                        },
                    )

                #
                # UNSUBSCRIBE
                #
                elif msg_type == "unsubscribe":
                    topic = message.get("topic")

                    if not topic:
                        send_message(
                            conn,
                            {
                                "type": "error",
                                "message": "Missing topic",
                            },
                        )

                        continue

                    self.broker.unsubscribe(
                        topic,
                        client_id,
                    )

                    send_message(
                        conn,
                        {
                            "type": "response",
                            "status": "ok",
                            "message": f"Unsubscribed from {topic}",
                        },
                    )

                #
                # PUBLISH
                #
                elif msg_type == "publish":
                    topic = message.get("topic")

                    payload = message.get(
                        "payload",
                        {},
                    )

                    if not topic:
                        send_message(
                            conn,
                            {
                                "type": "error",
                                "message": "Missing topic",
                            },
                        )

                        continue

                    count = self.broker.publish(
                        topic,
                        payload,
                        send_message,
                    )

                    send_message(
                        conn,
                        {
                            "type": "response",
                            "status": "ok",
                            "subscribers": count,
                        },
                    )

                #
                # TOPICS
                #
                elif msg_type == "topics":
                    send_message(
                        conn,
                        {
                            "type": "topics",
                            "topics": self.broker.topics(),
                        },
                    )

                #
                # SUBSCRIPTIONS
                #
                elif msg_type == "subscriptions":
                    send_message(
                        conn,
                        {
                            "type": "subscriptions",
                            "topics": self.broker.get_subscriptions(client_id),
                        },
                    )

                #
                # QUIT
                #
                elif msg_type == "quit":
                    send_message(
                        conn,
                        {
                            "type": "response",
                            "status": "ok",
                            "message": "Goodbye",
                        },
                    )

                    break

                #
                # UNKNOWN MESSAGE TYPE
                #
                else:
                    send_message(
                        conn,
                        {
                            "type": "error",
                            "message": f"Unknown message type '{msg_type}'",
                        },
                    )

        except (
            ConnectionError,
            ConnectionResetError,
            ConnectionAbortedError,
        ):
            pass

        except Exception:
            import traceback

            self.logger.exception("Unexpected error for %s", client_id,)

            traceback.print_exc()

        finally:
            self.broker.remove_client(client_id)

            try:
                conn.close()
            except Exception:
                pass

            self.logger.info("Disconnected: %s", client_id,)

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

        self.logger.info("PHASE 11 TOPIC BUS")
        self.logger.info("Serving on %s:%s",self.host,self.port, )

        while True:
            conn, addr = sock.accept()
            self.logger.info("Accepted connection from %s:%s", addr[0], addr[1],)

            threading.Thread(
                target=self.handle_client,
                args=(conn, addr),
                daemon=True,
            ).start()
