def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            result += chr((ord(char.upper()) - 65 + shift) % 26 + 65)
        else:
            result += char
    return result

def decrypt(text, shift):
    return encrypt(text, -shift)


text = input("Enter plaintext: ")
shift = int(input("Enter key: "))

encoding = encrypt(text, shift)
decoding = decrypt(encoding, shift)

print("Encrypted:", encoding)
print("Decrypted:", decoding)