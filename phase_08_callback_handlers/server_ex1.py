from server_2 import Server

server = Server(debug=False)


@server.command("hello")
def hello(client_id):
    return "Hello Client"


@server.command("time")
def time_cmd(client_id):
    from datetime import datetime

    return datetime.now()


@server.command("echo")
def echo(client_id, *args):
    return " ".join(args)


@server.command("add")
def add(client_id, a, b):
    return int(a) + int(b)


@server.command("help")
def help_handler(client_id):
    return """
Available Commands

help
    Show this help

hello
    Returns a greeting

time
    Returns current server time

echo <text>
    Echoes the supplied text

add <a> <b>
    Adds two numbers

quit
    Disconnects from server
""".strip()


server.run()
