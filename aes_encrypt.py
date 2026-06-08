from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher = Fernet(key)

message = "HELLO AES ENCRYPTION"

encrypted = cipher.encrypt(message.encode())

print("Original:", message)
print("Key:", key.decode())
print("Encrypted:", encrypted)