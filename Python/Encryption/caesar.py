message = "We attack at dawn"
key = 3

message_list = list(message)

print(message_list)

cipher_list = []

for letter in message_list:
    if letter == ' ':
        cipher_list.append(' ')
        continue
    cipher_list.append(chr(ord(letter) + key))

print(''.join(cipher_list))