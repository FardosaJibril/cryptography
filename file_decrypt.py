from cryptography.fernet import Fernet

with open("key.key", "rb") as key_file:
    key = key_file.read()

cipher = Fernet(key)

with open("data_encrypted.txt", "rb") as enc_file:
    encrypted_data = enc_file.read()

decrypted_data = cipher.decrypt(encrypted_data)

with open("data_decrypted.txt", "wb") as dec_file:
    dec_file.write(decrypted_data)

print("Decryption Completed Successfully")
print("Decrypted file created: data_decrypted.txt")