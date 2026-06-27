p = 23
g = 5

a = 4   # private key A
b = 3  # private key B

A = (g ** a) % p
B = (g ** b) % p

key_A = (B ** a) % p
key_B = (A ** b) % p

print("Shared Key (A):", key_A)
print("Shared Key (B):", key_B)










