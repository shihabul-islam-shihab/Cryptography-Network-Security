import numpy as np

# Take key matrix input
print("Enter 2x2 key matrix values:")
a = int(input("Enter k11: "))
b = int(input("Enter k12: "))
c = int(input("Enter k21: "))
d = int(input("Enter k22: "))

key = np.array([[a, b], [c, d]])

def encrypt(text):
    text = text.upper().replace(" ", "")
    
    if len(text) % 2 != 0:
        text += 'X'

    result = ""
    for i in range(0, len(text), 2):
        pair = [ord(text[i]) - 65, ord(text[i+1]) - 65]
        res = np.dot(key, pair) % 26
        result += chr(res[0] + 65) + chr(res[1] + 65)

    return result

# User input message
msg = input("Enter message: ")

print("Encrypted:", encrypt(msg))



