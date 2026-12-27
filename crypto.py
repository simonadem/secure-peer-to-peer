from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey, X25519PublicKey
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
import os 

# generates a public and private key pair for each peer using the X25519 algorithm

# creates a public and private key for each peer
def generate_keypair():
    private_key = X25519PrivateKey.generate()
    public_bytes = private_key.public_key().public_bytes(
        encoding=serialization.Encoding.Raw,
        format=serialization.PublicFormat.Raw,
    )
    return private_key, public_bytes

# figures out the shared key between the two peers using their own private key and the public key of the other peer
def derive_shared_key(private_key, peer_public_bytes):
    peer_public_key = X25519PublicKey.from_public_bytes(peer_public_bytes)
    shared_secret = private_key.exchange(peer_public_key)
    # derivation function to generate a session key from the shared secret
    return HKDF(
        algorithm=hashes.SHA256(),
        length=32,
        # ties the derived key to this app
        info=b"p2p-chat-session-key",
    ).derive(shared_secret)


# ecrypts the message using the derived key and AES-GCM encryption
def encrypt(key, plaintext):
    # generates a random nonce
    nonce = os.urandom(12)
    ciphertext = AESGCM(key).encrypt(nonce, plaintext, None)
    return nonce + ciphertext

# decrypts the message using the derived key
def decrypt(key, data):
    # seperates the nonce from the ciphertext
    nonce = data[:12]
    # seperates the cipher text from the nonce
    ciphertext = data[12:]
    # decrypts the cipher text using the key, nonce and cipher text
    plaintext = AESGCM(key).decrypt(nonce, ciphertext, None)
    # returns the plaintext
    return plaintext

