from phase_08_callback_handlers.v3.client import Client

with Client() as client:
    print(client.send("hello"))
    print(client.send("echo hello world"))
    print(client.send("add 10 20"))
    print(client.send("time"))
    print(client.send("help"))
