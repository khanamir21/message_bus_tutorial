import sys

from client import Client
from protocol import recv_message

if len(sys.argv) > 1:
    channel = sys.argv[1]
else:
    channel = input("Channel: ").strip()

client = Client()

response = client.send(f"subscribe {channel}")

print(response)

print(f"Listening on channel '{channel}'")

try:
    while True:
        message = recv_message(client.sock)

        print(message)

except KeyboardInterrupt:
    print("\nDisconnecting...")

finally:
    client.close()
