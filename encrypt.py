from cryptography.fernet import Fernet

key = Fernet.generate_key()

with open("secret.key", "wb") as key_file:
    key_file.write(key)

cipher = Fernet(key)

with open("file.txt", "rb") as file:
    data = file.read()

encrypted_data = cipher.encrypt(data)

with open("file_encrypted.enc", "wb") as enc_file:
    enc_file.write(encrypted_data)

print("File encrypted successfully!")