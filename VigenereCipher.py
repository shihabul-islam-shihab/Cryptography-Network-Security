def encrypt(text, key):
    result = ""
    key = key.upper()
    
    for i in range(len(text)):
        if text[i].isalpha():
            shift = ord(key[i % len(key)]) - 65
            result += chr((ord(text[i].upper()) - 65 + shift) % 26 + 65)
        else:
            result += text[i]
    return result


def decrypt(text, key):
    result = ""
    key = key.upper()
    
    for i in range(len(text)):
        if text[i].isalpha():
            shift = ord(key[i % len(key)]) - 65
            result += chr((ord(text[i].upper()) - 65 - shift) % 26 + 65)
        else:
            result += text[i]
    return result


text = input("Enter text: ")
key = input("Enter key: ")

enc = encrypt(text, key)
dec = decrypt(enc, key)

print("Encrypted:", enc)
print("Decrypted:", dec)