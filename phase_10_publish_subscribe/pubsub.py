import threading


class PubSubBroker:
    def __init__(self):
        self.lock = threading.Lock()
        self.subscribers = {}

    def subscribe(
        self,
        channel,
        client_id,
        conn,
    ):
        with self.lock:
            if channel not in self.subscribers:
                self.subscribers[channel] = {}

            self.subscribers[channel][client_id] = conn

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

    def publish(
        self,
        channel,
        message,
        send_func,
    ):

        with self.lock:
            clients = self.subscribers.get(
                channel,
                {},
            ).copy()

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
