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

    selected = random.sample(CHANNELS, random.randint(1, len(CHANNELS)))

    client = Client()

    for channel in selected:
        client.send(f"subscribe {channel}")

    print(f"Subscriber {index} -> {selected}")

    while True:
        msg = recv_message(client.sock)

        print(f"[SUB {index}] {msg}")


for i in range(NUM_SUBSCRIBERS):
    threading.Thread(
        target=subscriber_worker,
        args=(i,),
        daemon=True,
    ).start()

input("Press ENTER to quit...")
