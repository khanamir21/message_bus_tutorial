from client import Client

with Client() as client:
    print(client.send("hello"))

    print(client.send("stats"))

    print(client.send("clients"))
    print(client.send("quit"))
