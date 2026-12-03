# publisher.py

import random
import string
import time

from client import Client


def random_text(length=20):

    return "".join(random.choice(string.ascii_letters + string.digits)
                   for _ in range(length))


with Client() as client:
    counter = 0

    while True:
        topic = input("topic> ").strip()

        if not topic:
            continue

        text = input("message> ").strip()

        if not text:
            text = random_text()

        counter += 1

        response = client.publish(
            topic,
            {
                "message_id": counter,
                "timestamp": time.time(),
                "text": text,
            },
        )

        print(response)
