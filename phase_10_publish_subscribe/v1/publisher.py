from client import Client

with Client() as client:
    while True:
        text = input("message> ")

        print(client.send(f"publish news {text}"))
