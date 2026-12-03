# pubsub.py

import threading
import time
from datetime import UTC, datetime


class PubSubBroker:
    HEARTBEAT_SLEEP_INTERVAL: int = 10

    def __init__(self):

        self.lock = threading.Lock()

        #
        # topic -> client_id -> conn
        #
        self.topic_subscribers = {}

        #
        # client_id -> set(topics)
        #
        self.client_subscriptions = {}
        print("Creating broker")
        self.heartbeat_thread = threading.Thread(
            target=self._heartbeat_loop,
            daemon=True,
        )

        self.heartbeat_thread.start()
        print("Starting heartbeat thread")

    #
    # Topic Matching
    #

    def topic_matches(
        self,
        subscription,
        topic,
    ):

        if subscription == "*":
            return True

        if subscription.endswith(".*"):
            prefix = subscription[:-2]

            return topic == prefix or topic.startswith(prefix + ".")

        return subscription == topic

    #
    # Subscribe
    #

    def subscribe(
        self,
        topic,
        client_id,
        conn,
    ):
        with self.lock:
            if topic not in self.topic_subscribers:
                self.topic_subscribers[topic] = {}

            self.topic_subscribers[topic][client_id] = conn

            if client_id not in self.client_subscriptions:
                self.client_subscriptions[client_id] = set()

            self.client_subscriptions[client_id].add(topic)

    #
    # Unsubscribe
    #

    def unsubscribe(
        self,
        topic,
        client_id,
    ):
        with self.lock:
            #
            # Remove client from topic
            #
            subscribers = self.topic_subscribers.get(topic)

            if subscribers is not None:
                subscribers.pop(
                    client_id,
                    None,
                )

                #
                # Remove empty topic
                #
                if len(subscribers) == 0:
                    self.topic_subscribers.pop(
                        topic,
                        None,
                    )

            #
            # Remove topic from client's subscriptions
            #
            subscriptions = self.client_subscriptions.get(client_id)

            if subscriptions is not None:
                subscriptions.discard(topic)

                #
                # Remove client if no subscriptions remain
                #
                if len(subscriptions) == 0:
                    self.client_subscriptions.pop(
                        client_id,
                        None,
                    )

    #
    # Publish
    #

    def publish(
        self,
        topic,
        payload,
        send_func,
    ):

        with self.lock:
            targets = {}

            for (
                subscription,
                subscribers,
            ) in self.topic_subscribers.items():
                if self.topic_matches(
                    subscription,
                    topic,
                ):
                    targets.update(subscribers)

        count = 0

        dead_clients = []

        event = {
            "type": "event",
            "topic": topic,
            "payload": payload,
        }

        for client_id, conn in targets.items():
            try:
                send_func(
                    conn,
                    event,
                )

                count += 1

            except Exception:
                dead_clients.append(client_id)

        for client_id in dead_clients:
            self.remove_client(client_id)

        return count

    #
    # Topics
    #

    def topics(self):

        with self.lock:
            return sorted(self.topic_subscribers.keys())

    #
    # Subscriptions
    #

    def get_subscriptions(
        self,
        client_id,
    ):

        with self.lock:
            subscriptions = self.client_subscriptions.get(
                client_id,
                set(),
            )

            return sorted(subscriptions)

    #
    # Remove Client
    #

    def remove_client(
        self,
        client_id,
    ):

        with self.lock:
            for subscribers in self.topic_subscribers.values():
                subscribers.pop(
                    client_id,
                    None,
                )

            self.client_subscriptions.pop(
                client_id,
                None,
            )

    #
    # Heartbeat
    #

    def _heartbeat_loop(self):
        while True:
            time.sleep(self.HEARTBEAT_SLEEP_INTERVAL)
            self.send_heartbeat()

    def send_heartbeat(self):

        with self.lock:
            clients = {}

            #
            # Deduplicate clients that may
            # be subscribed to multiple topics
            #
            for subscribers in self.topic_subscribers.values():
                clients.update(subscribers)

        print(f"SERVER HEARTBEAT clients={len(clients)}")

        dead_clients = []

        for client_id, conn in clients.items():
            try:
                from protocol import send_message

                send_message(
                    conn,
                    {
                        "type": "heartbeat",
                        "timestamp": time.time(),
                        "created_at": datetime.now(UTC).isoformat(),
                    },
                )

            except Exception:
                dead_clients.append(client_id)

        for client_id in dead_clients:
            self.remove_client(client_id)

            print(f"Removed dead client {client_id}")
