import time

def encrypt(text):
    return [ord(c) ^ 123 for c in text]

message = "HELLO STREAM CIPHER PERFORMANCE TEST"

start_time = time.time()

cipher = encrypt(message)

end_time = time.time()

print("Original Text:", message)
print("Encrypted:", cipher)
print("Time Taken (seconds):", end_time - start_time)