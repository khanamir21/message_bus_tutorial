# subscriber.py

import json
import sys

from client import Client
from logger_config import get_logger

logger = get_logger("Subscriber")


if len(sys.argv) > 1:
    topic = sys.argv[1]
else:
    topic = input("Topic: ").strip()


client = Client()

response = client.subscribe(topic)

logger.info(
    "Subscribed response:\n%s",
    json.dumps(
        response,
        indent=4,
    ),
)

logger.info(
    "Listening on '%s'",
    topic,
)

try:

    while True:

        message = client.receive()

        msg_type = message.get(
            "type"
        )

        #
        # Heartbeat
        #
        if msg_type == "heartbeat":

            logger.debug(
                "Heartbeat: %s",
                json.dumps(
                    message,
                    indent=4,
                ),
            )

            continue

        #
        # Event
        #
        if msg_type == "event":

            logger.info(
                "\n%s\n%s\n%s",
                "=" * 80,
                json.dumps(
                    message,
                    indent=4,
                ),
                "=" * 80,
            )

            continue

        #
        # Other server message
        #
        logger.info(
            "Server message:\n%s",
            json.dumps(
                message,
                indent=4,
            ),
        )

except KeyboardInterrupt:

    logger.info(
        "Disconnecting..."
    )

except Exception as ex:

    logger.exception(
        "Connection lost: %s",
        ex,
    )

finally:

    client.close()

    logger.info(
        "Client closed"
    )
