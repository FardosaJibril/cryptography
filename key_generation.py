from cryptography.fernet import Fernet

key = Fernet.generate_key()

print("Key Generation Process")
print("----------------------")
print("Generated Key:", key.decode())