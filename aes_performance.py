from cryptography.fernet import Fernet
import time

key = Fernet.generate_key()
cipher = Fernet(key)

message = b"Performance testing for AES encryption system"

start_encrypt = time.time()
encrypted = cipher.encrypt(message)
end_encrypt = time.time()

start_decrypt = time.time()
decrypted = cipher.decrypt(encrypted)
end_decrypt = time.time()

print("AES Performance Testing")
print("----------------------")
print("Encryption Time:", end_encrypt - start_encrypt, "seconds")
print("Decryption Time:", end_decrypt - start_decrypt, "seconds")