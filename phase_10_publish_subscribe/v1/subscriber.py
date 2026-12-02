from client import Client
from protocol import recv_message

client = Client()

print(client.send("subscribe news"))

try:
    while True:
        print(recv_message(client.sock))

except KeyboardInterrupt:
    client.close()
