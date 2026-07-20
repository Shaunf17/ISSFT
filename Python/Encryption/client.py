from cryptography.hazmat.primitives.asymmetric import rsa, padding  # Import RSA encryption and padding algorithms
from cryptography.hazmat.primitives import hashes  # Import hashing algorithms used by RSA
from cryptography.hazmat.primitives import serialization  # Import tools for converting keys into a readable format


class Client:

    def __init__(self, name):  # Runs automatically whenever a new Client is created

        self.name = name  # Store the client's name

        # Generate a new RSA private key
        self.private_key = rsa.generate_private_key(
            public_exponent=65537,  # Standard RSA public exponent
            key_size=2048           # Generate a 2048-bit key for good security
        )

        # Generate the matching public key from the private key
        self.public_key = self.private_key.public_key()

    def encrypt_message(self, message, recipient_public_key):  # Encrypt a message for another client

        # Encrypt the message using the recipient's public key
        encrypted = recipient_public_key.encrypt(
            message.encode(),  # Convert the text into bytes
            padding.OAEP(  # Use OAEP padding for secure RSA encryption
                mgf=padding.MGF1(algorithm=hashes.SHA256()),  # Generate secure random padding
                algorithm=hashes.SHA256(),  # Use SHA256 as the hashing algorithm
                label=None  # No additional label is required
            )
        )

        return encrypted  # Return the encrypted message

    def decrypt_message(self, encrypted_message):  # Decrypt a received message

        # Use this client's private key to decrypt the message
        decrypted = self.private_key.decrypt(
            encrypted_message,
            padding.OAEP(  # The padding must match the encryption method
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None
            )
        )

        return decrypted.decode()  # Convert the decrypted bytes back into readable text


# ----------------------------
# Create two clients, each with their own public/private key pair

alice = Client("Alice")
bob = Client("Bob")

# Alice sends Bob a message

message = "Hello Bob!"  # The original message Alice wants to send

print("Original:")
print(message)

# Encrypt the message using Bob's public key
encrypted = alice.encrypt_message(
    message,
    bob.public_key
)

print("\nEncrypted:")
print(encrypted)

# Bob decrypts the message using his private key
decrypted = bob.decrypt_message(encrypted)

print("\nBob decrypted:")
print(decrypted)

# ----------------------------
# Bob replies to Alice

reply = "Hi Alice!"  # Bob's reply

# Encrypt the reply using Alice's public key
encrypted_reply = bob.encrypt_message(
    reply,
    alice.public_key
)

print("\nEncrypted Reply:")
print(encrypted_reply)

print("\nAlice decrypted:")

# Alice decrypts the reply using her private key
print(alice.decrypt_message(encrypted_reply))

#----------------------------
# Display Alice's public key in PEM format

print(
    alice.public_key.public_bytes(
        encoding=serialization.Encoding.PEM,  # Export the key in PEM format
        format=serialization.PublicFormat.SubjectPublicKeyInfo  # Standard public key format
    ).decode()  # Convert the bytes into readable text
)

print("\nBob's Public Key:")

# Display Bob's public key in PEM format
print(
    bob.public_key.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo
    ).decode()
)

print("\nAlice writes:")
print(message)

print("\nEncrypting with Bob's public key...")

print("\nCiphertext:")
print(encrypted)

print("\nBob uses his private key...")

print("\nMessage:")
print(decrypted)