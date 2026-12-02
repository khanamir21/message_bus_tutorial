# from phase_08_callback_handlers.v3.server_3 import Server
from server_3 import Server

server = Server(debug=False)


@server.command("hello", "Returns a greeting")
def hello(client_id):
    return "Hello Client"


@server.command("time", "Returns current server time")
def time_cmd(client_id):
    from datetime import datetime

    return str(datetime.now())


@server.command("echo", "Echoes supplied text")
def echo(client_id, *args):
    return " ".join(args)


@server.command("add", "Adds two numbers")
def add(client_id, a, b):
    return int(a) + int(b)


@server.command("help", "Shows available commands")
def help_handler(client_id):

    lines = ["Available Commands", ""]

    for command, help_text in sorted(server.command_help.items()):
        lines.append(f"{command:<10} {help_text}")

    return "\n".join(lines)


server.run()
