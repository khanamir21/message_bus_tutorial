import struct

HEADER_SIZE = 4


def recv_exact(sock, size):
    """
    Read exactly size bytes.
    """

    data = bytearray()

    while len(data) < size:
        chunk = sock.recv(size - len(data))

        if not chunk:
            raise ConnectionError("Socket closed")

        data.extend(chunk)

    return bytes(data)


def send_message(sock, message):

    payload = message.encode("utf-8")

    header = struct.pack("!I", len(payload))

    sock.sendall(header + payload)


def recv_message(sock):

    header = recv_exact(sock, 4)

    length = struct.unpack("!I", header)[0]

    payload = recv_exact(sock, length)

    return payload.decode("utf-8")
