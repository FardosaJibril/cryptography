from cryptography.fernet import Fernet

key = Fernet.generate_key()
cipher = Fernet(key)

with open("key.key", "wb") as key_file:
    key_file.write(key)

with open("data.txt", "rb") as file:
    data = file.read()

encrypted_data = cipher.encrypt(data)

with open("data_encrypted.txt", "wb") as enc_file:
    enc_file.write(encrypted_data)

print("File Encryption Completed Successfully")
print("Encrypted file created: data_encrypted.txt")