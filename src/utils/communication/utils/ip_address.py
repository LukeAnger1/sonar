import socket
import re
from urllib.parse import unquote

def is_port_available(port: int) -> bool:
    """
    Check if a port is available for use.
    """
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:  # type: ignore
        return s.connect_ex(("localhost", port)) != 0  # type: ignore


def get_port(rank: int, num_users: int) -> int:
    """
    Get the port number for the given rank.
    """
    start = 50051
    while True:
        port = start + rank
        if is_port_available(port):
            return port
        # if we increment by 1 then it's likely that
        # the next node will also have the same port number
        start += num_users
        if start > 65535:
            raise Exception(f"No available ports for node {rank}")


def parse_peer_address(peer: str) -> str:
    # Remove 'ipv4:' or 'ipv6:' prefix
    if peer.startswith(("ipv4:", "ipv6:")):
        peer = peer.split(":", 1)[1]

    # Handle IPv6 address
    if peer.startswith("["):
        # Extract IPv6 address
        match = re.match(r"\[([^\]]+)\]", peer)
        if match:
            return unquote(match.group(1))  # Decode URL-encoded characters
    else:
        # Handle IPv4 address or hostname
        return peer.rsplit(":", 1)[0]  # Remove port number
    return ""
