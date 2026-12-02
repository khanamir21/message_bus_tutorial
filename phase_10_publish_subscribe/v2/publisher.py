from client import Client

with Client() as client:
    while True:
        channel = input("channel> ").strip()
        text = input("message> ").strip()

        print(client.send(f"publish {channel} {text}"))
