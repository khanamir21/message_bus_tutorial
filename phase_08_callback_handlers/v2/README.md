
Version 2 represents a significant evolution from a simple callback-based TCP server into a more structured command-processing framework. While Version 1 relied on a single @server.on_message callback to process all incoming client messages, Version 2 introduces a decorator-based command registration system using @server.command(). Each command is now implemented as an independent function and automatically registered in a command handler dictionary, making the server easier to extend, maintain, and document.

Server Class Renamed and Reorganized

The server class was renamed from TCPServer to Server, and the command-processing logic was moved from a single callback function into dedicated server methods. The server now contains separate routines for command registration, command execution, statistics collection, throughput reporting, client handling, and server startup. This creates a cleaner separation of responsibilities and makes the code easier to enhance in future versions.

Introduction of Command Registration Decorator

Version 1 supported only one message callback registered through:

@server.on_message


Version 2 replaces this model with:

@server.command("hello")
@server.command("echo")
@server.command("add")


This change allows multiple commands to coexist without requiring a large if/elif block within a single handler. Each command can now be implemented independently and registered automatically during startup.

Automatic Command Parsing and Dispatching

Version 1 passed the entire message directly to a callback, forcing the callback function to interpret every request. Version 2 introduces the execute_command() routine, which automatically parses incoming client messages into a command name and argument list, locates the appropriate handler, and invokes it dynamically. This transforms the server into a true command-processing framework and significantly reduces application-level parsing code.

Command Help System Added

A new command help registry was introduced through the command_help dictionary. Each command can now be registered with descriptive help text:

@server.command("hello", "Returns a greeting")


This information is used by the new help command to generate automatic command documentation at runtime. Version 1 had no built-in mechanism for documenting available commands.

Throughput and Statistics Collection

Version 2 introduces server performance monitoring capabilities. New statistics are maintained including:

Total messages processed
Per-client message counts
Number of active clients
Messages per second throughput

A dedicated stats_reporter() background thread periodically displays throughput information for both the server and connected clients. Version 1 contained no performance measurement or monitoring features.

Client Tracking Added

Version 1 identified clients using socket addresses but did not maintain any client-specific state. Version 2 generates a unique client identifier using:

client_id = f"{addr[0]}:{addr[1]}"


and stores per-client statistics in a shared dictionary protected by a threading lock. This lays the groundwork for future features such as client management, authentication, quotas, and monitoring.

Thread-Safe Shared State

Version 2 introduces:

self.stats_lock = threading.Lock()


for protecting shared statistics data structures accessed by multiple client threads. Version 1 created a thread per connection but did not require coordination of shared mutable data. The addition of locks makes the statistics subsystem safe in a concurrent environment.

Enhanced Error Handling

Version 1 largely delegated validation and command processing to the callback function. Version 2 centralizes command-related error handling by detecting:

Empty commands
Unknown commands
Invalid argument counts
Runtime command exceptions

This prevents individual command handlers from destabilizing the server and provides more consistent error reporting to clients.

New Built-In Commands Demonstrating the Framework

Version 2 expands the example command set to demonstrate the new framework. New commands include:

echo - Returns supplied text
add - Adds two numeric arguments
help - Displays available commands and descriptions

These commands showcase argument parsing, dynamic dispatch, and command documentation capabilities that were not present in Version 1.

Network Protocol

The underlying network protocol remains unchanged in Version 2. Both client and server continue to use raw TCP messages with:

sendall()
recv()


and UTF-8 text encoding. No message framing or protocol enhancements were introduced in this version. Those improvements are deferred to Version 3.

Overall, Version 2 transforms the project from a simple callback-driven TCP server into a reusable command-processing framework with automatic command registration, argument parsing, runtime help generation, throughput monitoring, client statistics tracking, and improved error handling while retaining full backward compatibility with the existing raw TCP communication model.