Version 2 to Version 3 Changes

Version 3 focuses on improving the reliability, reusability, and maintainability of the communication layer. While Version 2 already provided a flexible command-processing framework with throughput monitoring and command registration, communication was still based on raw TCP send() and recv() calls. Version 3 introduces a dedicated protocol layer, a reusable client library, and a message framing mechanism that eliminates several limitations of raw TCP communication.

Introduction of a Dedicated Protocol Module

A major architectural enhancement in Version 3 is the creation of protocol.py, which centralizes all message transport functionality. In Version 2, network communication logic was scattered throughout the server and client code using direct sendall() and recv() operations. Version 3 encapsulates these responsibilities in dedicated protocol routines including send_message(), recv_message(), and recv_exact(). This separation improves maintainability and allows future protocol enhancements to be implemented without modifying application logic.

Length-Prefixed Message Framing

Version 2 relied on:

conn.recv(1024)


to obtain incoming messages. Because TCP is a stream-oriented protocol, there is no guarantee that a complete application message will arrive in a single receive operation. Version 3 solves this issue by implementing a length-prefixed protocol in protocol.py. Each outgoing message now contains a fixed-size four-byte header that specifies the payload length, allowing the receiver to read exactly one complete message regardless of how the TCP stream is segmented. This significantly improves protocol reliability.

Reliable Message Reception

Version 3 introduces the recv_exact() routine in protocol.py. This function repeatedly reads data until the required number of bytes has been received. By guaranteeing complete header and payload reception, it eliminates partial-read issues that can occur when relying on a single recv() call. This provides a robust foundation for all future protocol operations.

Server Migrated to Protocol-Based Communication

In Version 2, the server handled communication using:

data = conn.recv(1024)
message = data.decode(...)
conn.sendall(...)


Version 3 replaces this approach with:

message = recv_message(conn)
send_message(conn, response)


The server is therefore no longer dependent on low-level socket details and instead operates at the application-message level. This simplifies the client handling logic and improves readability.

Conversion of Client Script into a Reusable Client Class

Version 2 used a standalone interactive client program that directly managed socket creation, sending, receiving, and cleanup. Version 3 introduces a reusable Client class located in client.py. This encapsulates connection management and exposes a simple API for sending commands and receiving responses. The result is a cleaner, object-oriented design that can be embedded into other applications without duplicating networking code.

Request-Response Abstraction

Version 3 adds a dedicated:

Client.send()


method that performs both transmission and response retrieval in a single operation. This method hides protocol implementation details from application code and provides a simple request-response interface that is easier to use and test than the manual send/receive sequence used in Version 2.

Context Manager Support

The new client class implements:

__enter__()
__exit__()


allowing clients to be used with Python's with statement:

with Client() as client:
    ...


This ensures automatic cleanup and proper socket closure even when exceptions occur. Version 2 required explicit socket management by the caller.

Graceful Client Shutdown

Version 3 introduces a dedicated close() method that attempts to send a "quit" command before terminating the socket connection. This allows the server to perform normal client cleanup and maintain accurate statistics. Version 2 simply relied on socket shutdown when the application exited.

Improved Data Type Handling

The send_message() routine now converts outgoing messages using:

str(message).encode("utf-8")


This enhancement allows command handlers to return values such as integers, dates, booleans, or other objects without needing explicit conversion at every call site. In Version 2, callers were responsible for ensuring that the data sent to the socket had already been converted into a string representation.

Enhanced Exception Handling

Version 3 introduces more specific client communication error handling, including separate handling for:

ConnectionResetError
BrokenPipeError

This provides clearer diagnostics when clients disconnect unexpectedly or network failures occur. Version 2 used a more generic exception handler for most communication failures.

Demonstration Client Added

A new example program, client_class_ex1.py, demonstrates how the reusable client library can be used to execute multiple commands programmatically. This provides a much better foundation for automated testing and application integration than the interactive-only client available in Version 2.

Summary

Version 3 does not significantly change the command-processing framework introduced in Version 2. Instead, it strengthens the infrastructure beneath it by introducing a dedicated protocol layer, reliable message framing, reusable client APIs, automatic resource management, improved type handling, and more robust communication error handling. These changes transform the project from a simple command server into a more professional client/server framework that is better suited for future enhancements such as remote procedure calls, distributed messaging, clustering, and node-to-node communication.

Explaining of each function and module
recv_exact() - protocol.py

The recv_exact() routine, located in protocol.py, reliably reads a specified number of bytes from a TCP socket. Since a single recv() call may return only part of the requested data, this routine repeatedly calls recv() until the exact number of bytes has been received or the connection is closed. It serves as a low-level utility used by higher-level protocol functions to ensure complete and accurate message reception.

send_message() - protocol.py

The send_message() routine, located in protocol.py, implements the application's message framing protocol by encoding a message as UTF-8 and prefixing it with a four-byte length header. This allows the receiver to determine exactly how many bytes belong to the message payload, preventing message boundary issues commonly encountered when using raw TCP streams.

recv_message() - protocol.py

The recv_message() routine, located in protocol.py, receives a complete application message using the length-prefixed protocol. It first reads the four-byte length header, extracts the payload size, then retrieves and decodes the payload into a UTF-8 string. This abstraction hides the complexity of TCP stream processing and provides a simple message-oriented interface.

Client.send() - client_class.py

The send() method, located in client_class.py, provides a simple request-response interface for client applications. It sends a command to the server using the protocol framing routines and waits synchronously for the server's response before returning the result to the caller. This method allows application code to communicate with the server without needing to manage sockets or protocol details directly.

Server.command() - server_3.py

The command() decorator, located in server_3.py, provides a flexible mechanism for registering command handlers with the server. When applied to a function, it stores the function in the server's command registry and associates optional help text with the command name. This design allows new commands to be added easily without modifying the server's core command dispatching logic.

Server.execute_command() - server_3.py

The execute_command() routine, located in server_3.py, serves as the server's command dispatcher. It parses an incoming message, extracts the command name and arguments, locates the corresponding registered handler, and executes it while providing centralized error handling for unknown commands, invalid parameters, and runtime exceptions. This routine forms the core of the command-processing framework.

Server.handle_client() - server_3.py

The handle_client() routine, located in server_3.py, manages all communication with an individual client connection. It continuously receives protocol-framed messages, updates usage statistics, processes client commands, sends responses, handles graceful disconnect requests, and performs cleanup when the connection terminates. Each connected client is serviced by a dedicated thread running this routine.

Server.stats_reporter() - server_3.py

The stats_reporter() routine, located in server_3.py, runs as a background thread and periodically reports server throughput and per-client message rates. By comparing current statistics with previously recorded values, it calculates messages processed per second and provides operational visibility into server performance and client activity.

Server.run() - server_3.py

The run() routine, located in server_3.py, serves as the main entry point of the server application. It initializes the listening socket, enables address reuse, starts the statistics reporting thread, accepts incoming client connections, and creates a dedicated handler thread for each client. This routine coordinates the overall operation and lifecycle of the message bus server.

Example Command Handlers - server_ex3.py

The command handlers located in server_ex3.py demonstrate how application functionality can be added to the server through the decorator-based command framework. Commands such as hello, time, echo, add, and help encapsulate specific business logic while relying on the server's registration and dispatch mechanisms for execution. This structure cleanly separates communication infrastructure from application-specific functionality.