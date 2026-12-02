# Python Message Bus Tutorial

A step-by-step journey through building a TCP-based Message Bus in Python from first principles. This project is organized as a series of incremental phases, with each phase introducing a new networking, messaging, or distributed systems concept while building on the previous implementation.

The primary goal is educational: to understand how real-world messaging systems evolve from simple socket communication into more sophisticated architectures supporting command dispatching, protocol design, publish/subscribe messaging, and reliability features.

---

## Learning Objectives

By working through the phases of this tutorial, you will gain hands-on experience with:

- TCP Socket Programming
- Client/Server Architecture
- Request/Response Protocols
- Multi-Client Communication
- Threading and Concurrency
- Callback Functions
- Decorators
- Command Dispatching
- Message Framing
- Protocol Design
- Throughput Monitoring
- Publish/Subscribe Systems
- Topic Routing
- Reliability Patterns
- Foundations of Distributed Systems

---

## Project Structure

```text
message_bus_tutorial/
│
├── notes/
│
├── phase_01_single_server/
├── phase_02_single_client/
├── phase_03_request_response/
├── phase_04_multiple_messages/
├── phase_05_graceful_shutdown/
├── phase_06_multiple_clients/
├── phase_07_echo_server/
│
├── phase_08_callback_handlers/
│   ├── v1/
│   ├── v2/
│   └── v3/
│
├── phase_09_statistics/
├── phase_10_publish_subscribe/
├── phase_11_topics/
└── phase_12_reliability/
```

---

## Learning Path

| Phase | Topic |
|---------|---------|
| Phase 1 | Single TCP Server |
| Phase 2 | Single TCP Client |
| Phase 3 | Request/Response Communication |
| Phase 4 | Multiple Message Exchanges |
| Phase 5 | Graceful Connection Shutdown |
| Phase 6 | Multiple Concurrent Clients |
| Phase 7 | Echo Server |
| Phase 8 | Callback Handlers and Command Framework |
| Phase 9 | Statistics and Throughput Monitoring |
| Phase 10 | Publish/Subscribe Messaging |
| Phase 11 | Topic-Based Messaging |
| Phase 12 | Reliability Features |

Each phase is designed to be self-contained and runnable independently. The code in later phases intentionally builds upon concepts introduced in earlier phases.

---

## Phase Highlights

### Phase 1 - Single Server

Introduces the most fundamental building block of network programming: a TCP server that listens for incoming connections.

Topics covered:

- Creating sockets
- Binding to an address
- Listening for connections
- Accepting client connections

---

### Phase 2 - Single Client

Introduces a TCP client capable of connecting to the server.

Topics covered:

- Connecting to a remote endpoint
- Sending data
- Receiving data
- Basic socket lifecycle

---

### Phase 3 - Request/Response

Introduces a request/response communication model.

Topics covered:

- Client requests
- Server responses
- Command execution flow
- Message exchange patterns

---

### Phase 4 - Multiple Messages

Moves beyond single exchanges and introduces continuous communication over a connection.

Topics covered:

- Connection reuse
- Interactive messaging
- Conversation-oriented communication

---

### Phase 5 - Graceful Shutdown

Adds proper connection termination behavior.

Topics covered:

- Detecting disconnects
- Cleanup logic
- Graceful shutdown procedures

---

### Phase 6 - Multiple Clients

Introduces concurrent client processing.

Topics covered:

- Thread-per-client architectures
- Concurrent connections
- Shared server resources

---

### Phase 7 - Echo Server

Creates a practical application that echoes messages back to clients.

Topics covered:

- Message processing
- Request handling
- Client interaction patterns

---

### Phase 8 - Callback Handlers

Transforms the server into a command-processing framework.

Topics covered:

- Callback registration
- Decorators
- Dynamic command dispatch
- Command handlers
- Modular command design

#### Version 1

Introduces a single callback handler using:

```python
@server.on_message
```

All commands are processed through a single message handler.

#### Version 2

Introduces:

```python
@server.command()
```

Major improvements:

- Command registration
- Dynamic command dispatching
- Command help system
- Input parsing
- Throughput monitoring
- Per-client statistics

Example:

```python
@server.command("hello")
def hello(client_id):
    return "Hello Client"
```

#### Version 3

Introduces a dedicated protocol layer and reusable client library.

Major improvements:

- Length-prefixed message framing
- Reliable message transport
- Reusable Client class
- Context manager support
- Protocol abstraction
- Improved exception handling

Example:

```python
with Client() as client:
    print(client.send("hello"))
```

---

### Phase 9 - Statistics

Focuses on measuring system behavior.

Topics covered:

- Message throughput
- Client metrics
- Performance reporting
- Monitoring techniques

---

### Phase 10 - Publish/Subscribe

Introduces event-driven messaging.

Topics covered:

- Publishers
- Subscribers
- Message distribution
- Decoupled communication

---

### Phase 11 - Topics

Extends the publish/subscribe model with topic-based routing.

Topics covered:

- Topic subscriptions
- Selective message delivery
- Routing concepts

---

### Phase 12 - Reliability

Introduces reliability mechanisms commonly found in real messaging systems.

Topics covered:

- Delivery guarantees
- Acknowledgements
- Retry logic
- Fault tolerance

---

## Design Principles

Throughout the project, several principles are emphasized:

### Incremental Development

Each phase introduces a small number of concepts, making the evolution of the system easy to understand.

### Simplicity First

Every phase begins with the simplest possible implementation before introducing additional complexity.

### Educational Focus

The objective is understanding networking concepts rather than building a production-ready message broker.

### Progressive Refactoring

Later phases improve earlier designs without losing sight of how and why those design decisions evolved.

---

## Future Enhancements

Possible future directions include:

- Authentication and authorization
- Client identities
- Connection pooling
- Message persistence
- Clustering
- Distributed worker nodes
- Remote procedure calls (RPC)
- Service discovery
- Heartbeats
- Dead letter queues
- Async I/O using `asyncio`
- Load balancing
- Horizontal scaling

---

## Running the Examples

Each phase contains its own runnable examples.

Typically:

```bash
python server.py
```

in one terminal and:

```bash
python client.py
```

in another.

Refer to the individual phase directories for implementation-specific details.

---

## Intended Audience

This tutorial is intended for:

- Beginning network programmers
- Python developers learning sockets
- Students studying distributed systems
- Software engineers interested in messaging architectures
- Anyone wanting to understand how message buses work internally

---

## License

MIT License

Feel free to use, modify, and extend this project for educational or commercial purposes.

---

## Author

**Amir Khan**

An educational exploration of network programming, messaging systems, and distributed computing built incrementally in Python.
