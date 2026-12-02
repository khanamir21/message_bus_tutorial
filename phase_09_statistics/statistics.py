import threading
from time import sleep, time


class Statistics:
    def __init__(self):
        self.lock = threading.Lock()

        self.start_time = time()

        self.total_messages = 0
        self.total_connections = 0

        self.client_stats = {}

    def connect(self, client_id):
        with self.lock:
            self.total_connections += 1
            self.client_stats[client_id] = {
                "messages": 0,
                "connected": time(),
            }

    def disconnect(self, client_id):
        with self.lock:
            self.client_stats.pop(client_id, None)

    def record_message(self, client_id):
        with self.lock:
            self.total_messages += 1

            if client_id in self.client_stats:
                self.client_stats[client_id]["messages"] += 1

    def summary(self):
        with self.lock:
            uptime = int(time() - self.start_time)

            return {
                "uptime_seconds": uptime,
                "total_messages": self.total_messages,
                "total_connections": self.total_connections,
                "active_clients": len(self.client_stats),
            }

    def client_summary(self):
        with self.lock:
            return {cid: data["messages"] for cid, data in self.client_stats.items()}

    def reporter(self, interval=5):

        last_total = 0
        last_client_stats = {}

        while True:
            sleep(interval)

            with self.lock:
                total_rate = (self.total_messages - last_total) / interval

                print("\n=== Statistics ===")

                print(
                    f"SERVER: "
                    f"{total_rate:.2f} msg/sec | "
                    f"Active Clients: "
                    f"{len(self.client_stats)}"
                )

                for client_id, data in self.client_stats.items():
                    current = data["messages"]

                    previous = last_client_stats.get(
                        client_id,
                        0,
                    )

                    rate = (current - previous) / interval

                    print(f"{client_id}: {rate:.2f} msg/sec ({current} total)")

                    last_client_stats[client_id] = current

                last_total = self.total_messages
