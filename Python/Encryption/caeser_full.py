def encrypt(message, key):
    cipher = []
    for letter in message:
        if letter == '':
            cipher.append(' ')
            continue
        cipher.append(chr(ord(letter) + key))
    return ''.join(cipher)


def decrypt(cipher, key):
    message = []
    for letter in cipher:
        if letter == '':
            cipher.append(' ')
            continue
        message.append(chr(ord(letter) - key))
    return ''.join(message)

cipher = encrypt("hello", 3)
plain = decrypt(cipher, 3)

print(cipher)
print(plain)