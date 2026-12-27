import threading
from config import BUFFER_SIZE
from crypto import generate_keypair, derive_shared_key, encrypt, decrypt
from auth import generate_identity, sign, verify, fingerprint

# establishes a secure handshake between the two peers using their long term identities 
def handshake(conn):
    id_private, id_public = generate_identity()
    private_key, public_bytes = generate_keypair()
    signature = sign(id_private, public_bytes)
    conn.sendall(id_public + public_bytes + signature)
    # receives peers identity, public key and signature
    data = conn.recv(32 + 32 + 64)
    peer_id_public = data[:32]
    peer_public_bytes = data[32:64]
    peer_signature = data[64:]

    verify(peer_id_public, peer_signature, peer_public_bytes)
    print('Your fingerprint:', fingerprint(id_public))
    print('Peer fingerprint:', fingerprint(peer_id_public))
    return derive_shared_key(private_key, peer_public_bytes)


# receives messages from the peer and decrypts them using the derived key
def receive(conn, key):
    while True:
        data = conn.recv(BUFFER_SIZE)
        if not data:
            print("Peer disconnected.")
            break
        print("Peer:", decrypt(key, data).decode("utf-8"))

def chat(conn):
    key = handshake(conn)
    threading.Thread(target=receive, args=(conn, key), daemon=True).start()
    while True:
        message = input()
        conn.sendall(encrypt(key, message.encode("utf-8")))