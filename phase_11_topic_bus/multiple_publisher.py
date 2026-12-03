# load_test_publishers.py

import random
import string
import threading
import time
from datetime import UTC, datetime

from client import Client

TOPICS = [
    "news",
    "sports",
    "weather",
    "finance",
    "sports.nfl",
    "sports.nba",
    "sports.mlb",
    "finance.crypto",
    "finance.stocks",
    "weather.tx",
    "weather.ca",
]

NUM_CLIENTS = 10
MESSAGES_PER_CLIENT = 100


def random_text(length=20):
    return "".join(random.choice(string.ascii_letters + string.digits)
                   for _ in range(length))


def publisher_worker(client_num):

    try:
        with Client() as client:
            for message_no in range(MESSAGES_PER_CLIENT):
                topic = random.choice(TOPICS)

                payload = {
                    "publisher": client_num,
                    "message_no": message_no,
                    "timestamp": time.time(),
                    "created_at": datetime.now(UTC).isoformat(),
                    "text": random_text(),
                }

                response = client.publish(
                    topic,
                    payload,
                )

                print(f"[PUB {client_num}] topic={topic} response={response}")

                time.sleep(
                    random.uniform(
                        0.01,
                        0.50,
                    )
                )

    except Exception as ex:
        print(f"Publisher {client_num} failed: {ex}")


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

print("\nLoad test complete")
