# subscriber_load_test.py

import json
import random
import threading

from client import Client

TOPICS = [
    "news",
    "sports",
    "weather",
    "finance",
    "sports.nfl",
    "sports.nba",
    "finance.crypto",
    "finance.stocks",
    "weather.tx",
]

NUM_SUBSCRIBERS = 50


def subscriber_worker(index):

    topic = random.choice(TOPICS)

    client = Client()

    response = client.subscribe(topic)

    print(f"Subscriber {index} subscribed to {topic}")

    print(
        json.dumps(
            response,
            indent=4,
        )
    )

    received = 0

    try:
        while True:
            message = client.receive()

            msg_type = message.get("type")

            #
            # Ignore heartbeats
            #
            if msg_type == "heartbeat":
                print(
                    json.dumps(
                        message,
                        indent=4,
                    )
                )
                continue

            #
            # Published event
            #
            if msg_type == "event":
                received += 1

                print(f"\n[SUB {index}] RECEIVED={received}")

                print(
                    json.dumps(
                        message,
                        indent=4,
                    )
                )

            else:
                print(f"\n[SUB {index}] SERVER MESSAGE")

                print(
                    json.dumps(
                        message,
                        indent=4,
                    )
                )

    except Exception as ex:
        print(f"[SUB {index}] disconnected: {ex}")

    finally:
        client.close()


for i in range(NUM_SUBSCRIBERS):
    threading.Thread(
        target=subscriber_worker,
        args=(i,),
        daemon=True,
    ).start()


input("Press ENTER to quit...")
