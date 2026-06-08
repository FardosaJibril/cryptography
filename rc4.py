def KSA(key):
    S = list(range(256))
    j = 0

    for i in range(256):
        j = (j + S[i] + key[i % len(key)]) % 256
        S[i], S[j] = S[j], S[i]

    return S


def PRGA(S, text_length):
    i = 0
    j = 0
    keystream = []

    for _ in range(text_length):
        i = (i + 1) % 256
        j = (j + S[i]) % 256
        S[i], S[j] = S[j], S[i]
        keystream.append(S[(S[i] + S[j]) % 256])

    return keystream


def encrypt(text, key):
    key = [ord(c) for c in key]
    S = KSA(key)
    keystream = PRGA(S, len(text))

    cipher = [ord(text[i]) ^ keystream[i] for i in range(len(text))]
    return cipher


message = "HELLO STREAM CIPHER"
key = "KEY123"

cipher = encrypt(message, key)

print("Original:", message)
print("Key:", key)
print("Encrypted:", cipher)