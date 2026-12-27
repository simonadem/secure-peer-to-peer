from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from cryptography.hazmat.primitives import serialization
import hashlib

# long term identity for signing and verifying messages
def generate_identity():
    private_key = Ed25519PrivateKey.generate()
    public_bytes = private_key.public_key().public_bytes(
        encoding=serialization.Encoding.Raw,
        format=serialization.PublicFormat.Raw,
    )
    return private_key, public_bytes

# signs the data using the private key
def sign(private_key, data):
    return private_key.sign(data)

# verifies the signature using the public key and the data
def verify(public_bytes, signature, data):
    public_key = Ed25519PublicKey.from_public_bytes(public_bytes)
    public_key.verify(signature, data)
    # return true only if the signature is valid
    return True


# comparing the values ensuring that the fingerprints match
def fingerprint(public_bytes):
    # keeps the hash short so it can be compared easily
    return hashlib.sha256(public_bytes).hexdigest()[:16]
