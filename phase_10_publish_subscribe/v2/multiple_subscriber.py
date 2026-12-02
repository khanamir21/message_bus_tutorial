# subscriber_load_test.py

import random
import threading

from client import Client
from protocol import recv_message

CHANNELS = [
    "news",
    "sports",
    "weather",
    "finance",
]

NUM_SUBSCRIBERS = 50


def subscriber_worker(index):

    channel = random.choice(CHANNELS)

    client = Client()

    print(f"Subscriber {index} subscribing to {channel}")

    print(client.send(f"subscribe {channel}"))

    count = 0

    while True:
        try:
            msg = recv_message(client.sock)

            count += 1

            print(f"[SUB {index}] [{channel}] {msg}")

        except Exception:
            print(f"[SUB {index}] disconnected")
            break


for i in range(NUM_SUBSCRIBERS):
    threading.Thread(
        target=subscriber_worker,
        args=(i,),
        daemon=True,
    ).start()

input("Press ENTER to quit...")
