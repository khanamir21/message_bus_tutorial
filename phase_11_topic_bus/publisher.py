# publisher.py

import json
import random
import string
import time
from datetime import UTC, datetime

from client import Client
from logger_config import get_logger

logger = get_logger("Publisher")


def random_text(length=20):
    return "".join(
        random.choice(
            string.ascii_letters
            + string.digits
        )
        for _ in range(length)
    )


try:

    with Client() as client:

        counter = 0

        logger.info("Publisher started")

        while True:

            topic = input("topic> ").strip()

            if not topic:
                continue

            text = input("message> ").strip()

            if not text:
                text = random_text()

            counter += 1

            payload = {
                "message_id": counter,
                "timestamp": time.time(),
                "created_at": (
                    datetime.now(
                        UTC
                    ).isoformat()
                ),
                "text": text,
            }

            logger.info(
                "Publishing topic=%s message_id=%s",
                topic,
                counter,
            )

            response = client.publish(
                topic,
                payload,
            )

            logger.info(
                "Publish response:\n%s",
                json.dumps(
                    response,
                    indent=4,
                ),
            )

except KeyboardInterrupt:

    logger.info(
        "Publisher stopped by user"
    )

except Exception as ex:

    logger.exception(
        "Publisher failed: %s",
        ex,
    )
