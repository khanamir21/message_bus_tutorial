# subscriber.py

import json
import sys

from client import Client

if len(sys.argv) > 1:
    topic = sys.argv[1]
else:
    topic = input("Topic: ").strip()


client = Client()

response = client.subscribe(topic)

print(
    json.dumps(
        response,
        indent=4,
    )
)

print(f"Listening on '{topic}'")

try:
    while True:
        message = client.receive()

        msg_type = message.get("type")

        #
        # Ignore heartbeat messages
        #
        if msg_type == "heartbeat":
            print(f"HEARTBEAT: {message}")
            continue

        #
        # Events
        #
        elif msg_type == "event":
            print("\n" + "=" * 80)

            print(
                json.dumps(
                    message,
                    indent=4,
                )
            )

            print("=" * 80)

        #
        # Everything else
        #
        else:
            print("\nSERVER MESSAGE")

            print(
                json.dumps(
                    message,
                    indent=4,
                )
            )

except KeyboardInterrupt:
    print("\nDisconnecting...")

except Exception as ex:
    print(f"\nConnection lost: {ex}")

finally:
    client.close()
