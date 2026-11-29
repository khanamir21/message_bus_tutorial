MsgBus

A lightweight Python TCP message bus framework designed to provide a clean, simple API for building message-driven applications.

This project demonstrates several important Python concepts:

Classes and objects
Instance variables
Methods
Decorators
Callbacks
Threading
TCP networking
Event-driven programming
Quick Start
Create a Server
from msgbus import Server

server = Server(
    host="127.0.0.1",
    port=8888
)


@server.on_message
def handle(client_id, message):

    if message.lower() == "hello":
        return "Hello Client"

    if message.lower() == "time":
        from datetime import datetime
        return str(datetime.now())

    if message.lower() == "quit":
        return "Goodbye"

    return f"Echo: {message}"


server.run()

Create a Client
from msgbus import Client

with Client() as client:

    while True:

        message = input("> ")

        response = client.send(message)

        print(response)

        if message.lower() == "quit":
            break

Architecture
Client
   |
   v
TCP Socket
   |
   v
Server
   |
   v
@server.on_message
   |
   v
User Callback
   |
   v
Response
   |
   v
Client

Core Concepts
The Server Class

The Server class manages:

TCP listening socket
Client connections
Message dispatching
Throughput statistics
Callback registration

Example:

server = Server(
    host="127.0.0.1",
    port=8888
)


This creates a server object configured to listen on:

127.0.0.1:8888

The Client Class

The Client class manages:

TCP connection setup
Message transmission
Receiving responses
Automatic cleanup

Example:

client = Client(
    host="127.0.0.1",
    port=8888
)

Message Handler Registration

The framework uses a decorator to register a callback function.

@server.on_message
def handle(client_id, message):
    return f"Echo: {message}"


This is equivalent to:

def handle(client_id, message):
    return f"Echo: {message}"

server.on_message(handle)


The function is stored internally and called automatically whenever a client sends a message.

Message Flow

When a client sends a message:

client.send("hello")


the following occurs:

Client
    |
    v
send()
    |
    v
TCP Socket
    |
    v
Server receives data
    |
    v
Message decoded
    |
    v
Registered callback invoked
    |
    v
Response generated
    |
    v
Response sent back
    |
    v
Client receives result

Example Commands
@server.on_message
def handle(client_id, message):

    if message == "hello":
        return "Hello Client"

    if message == "time":
        return "Current Time"

    return f"Echo: {message}"


Example session:

> hello
Hello Client

> time
2026-11-29 10:30:15

> test
Echo: test

Threading Model

Each client connection receives a dedicated worker thread.

Server
   |
   +-- Client 1 Thread
   |
   +-- Client 2 Thread
   |
   +-- Client 3 Thread
   |
   +-- Client N Thread


This allows multiple clients to communicate with the server simultaneously.

Throughput Statistics

The server can automatically display:

Total server throughput
Per-client throughput
Connected client count

Example:

=== Throughput ===
SERVER: 15,234.25 msg/sec | Clients: 2

127.0.0.1:51234: 7,621.10 msg/sec
127.0.0.1:51235: 7,613.15 msg/sec

Lifecycle of a Client Connection
Connection Established
Connected by 127.0.0.1:51234

Messages Exchanged
Received from 127.0.0.1:51234: hello

Connection Closed
Connection closed: 127.0.0.1:51234

Error Handling

Unexpected client disconnects are handled gracefully.

Examples:

Network failures
Client crashes
Forced disconnects

The server continues running and serving other clients.

Package Structure
msgbus/
│
├── LICENSE
├── pyproject.toml
├── README.md
│
├── examples/
│   ├── simple_client.py
│   └── simple_server.py
│
├── src/
│   └── msgbus/
│       ├── __init__.py
│       ├── client.py
│       └── server.py
│
└── tests/
    ├── test_client.py
    ├── test_connection.py
    └── test_server.py

Installation

For local development:

pip install -e .


After installation:

from msgbus import Server
from msgbus import Client

Future Enhancements

Planned features include:

Publish / Subscribe
client.publish(
    topic="orders.created",
    data=order
)

@server.subscribe("orders.created")
def handle_order(order):
    ...

Event Bus
bus.publish(
    "flight.cancelled",
    flight
)

@bus.subscribe("flight.cancelled")
def notify_passengers(flight):
    ...

JSON Messages
{
    "type": "order.created",
    "id": 123,
    "customer": "Amir"
}

AsyncIO Transport

Support for thousands of concurrent connections using:

asyncio.start_server(...)


instead of thread-per-client processing.

Inspiration

The callback architecture used by MsgBus follows the same principle seen in many popular frameworks.

For example:

@app.route("/")
def home():
    ...


and

@server.on_message
def handle(client_id, message):
    ...


Both register a callback that is executed automatically when an event occurs.

License

MIT License.