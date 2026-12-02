from server import Server

server = Server()


@server.command("hello", "Returns greeting")
def hello(client_id):
    return "Hello Client"


@server.command("stats", "Server statistics")
def stats(client_id):

    info = server.stats.summary()

    return (
        f"Active Clients: "
        f"{info['active_clients']}\n"
        f"Total Connections: "
        f"{info['total_connections']}\n"
        f"Total Messages: "
        f"{info['total_messages']}\n"
        f"Uptime: "
        f"{info['uptime_seconds']} seconds"
    )


@server.command("clients", "Connected client statistics")
def clients(client_id):

    stats = server.stats.client_summary()

    lines = []

    for cid, count in stats.items():
        lines.append(f"{cid} : {count}")

    return "\n".join(lines)


server.run()
