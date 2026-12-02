import threading
import time


class PubSubBroker:
    HEARTBEAT_SLEEP_INTERVAL = 30

    def __init__(self):
        self.lock = threading.Lock()
        self.subscribers = {}

        self.heartbeat_thread = threading.Thread(
            target=self._heartbeat_loop,
            daemon=True,
        )
        self.heartbeat_thread.start()

    def subscribe(self, channel, client_id, conn):
        with self.lock:
            if channel not in self.subscribers:
                self.subscribers[channel] = {}

            self.subscribers[channel][client_id] = conn

            print("SUBSCRIBE:")
            for ch, clients in self.subscribers.items():
                print(f"  {ch}: {list(clients.keys())}")

    def unsubscribe(
        self,
        channel,
        client_id,
    ):
        with self.lock:
            if channel not in self.subscribers:
                return

            self.subscribers[channel].pop(
                client_id,
                None,
            )

    def publish(self, channel, message, send_func):
        with self.lock:
            clients = self.subscribers.get(channel, {}).copy()

        print(f"PUBLISH {channel}")
        print(f"TARGETS: {list(clients.keys())}")

        count = 0

        for client_id, conn in clients.items():
            try:
                send_func(conn, f"[{channel}] {message}")

                count += 1

            except Exception:
                pass

        return count

    def channels(self):

        with self.lock:
            return sorted(self.subscribers.keys())

    def remove_client(self, client_id):
        with self.lock:
            for channel in self.subscribers.values():
                channel.pop(client_id, None)

    def _heartbeat_loop(self):
        while True:
            time.sleep(self.HEARTBEAT_SLEEP_INTERVAL)

            self.send_heartbeat()

    def send_heartbeat(self):
        with self.lock:
            # avoid sending twice to same connection
            clients = {}
            print("SERVER HEARTBEAT")
            for subscribers in self.subscribers.values():
                clients.update(subscribers)

        dead_clients = []

        for client_id, conn in clients.items():
            try:
                from protocol import send_message

                send_message(conn, "[SYSTEM] HEARTBEAT")

            except Exception:
                dead_clients.append(client_id)

        for client_id in dead_clients:
            self.remove_client(client_id)
