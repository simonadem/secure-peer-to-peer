import socket
from config import HOST, PORT

def host():
    # creates a socket obj
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # bind socket to host annd port
    server.bind((HOST, PORT))
    # listen for one incoming connection
    server.listen(1)
    conn, addr = server.accept()
    server.close()
    print(f"Connection from {addr} has been established.")
    return conn

# allows the peer to connect to the hosting peer
def join():
    conn = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    conn.connect((HOST, PORT))
    print(f"Connected to the host at {HOST}:{PORT}.")
    return conn



