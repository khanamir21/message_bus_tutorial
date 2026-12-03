# load_test_publishers.py

import random
import string
import threading
import time

from client import Client

CHANNELS = [
    "news",
    "sports",
    "weather",
    "finance",
]

NUM_CLIENTS = 10
MESSAGES_PER_CLIENT = 100


def random_message(length=20):
    return "".join(
        random.choice(string.ascii_letters + string.digits) for _ in range(length)
    )


def publisher_worker(client_num):
    try:
        with Client() as client:
            for i in range(MESSAGES_PER_CLIENT):
                channel = random.choice(CHANNELS)

                message = f"client={client_num} msg={i} text={random_message()}"

                response = client.send(f"publish {channel} {message}")

                print(f"[CLIENT {client_num}] {response}")

                time.sleep(random.uniform(0.1, 1.0))

    except Exception as ex:
        print(f"Client {client_num} failed: {ex}")


threads = []

for i in range(NUM_CLIENTS):
    t = threading.Thread(
        target=publisher_worker,
        args=(i,),
    )

    t.start()
    threads.append(t)

for t in threads:
    t.join()

print("Load test complete")
