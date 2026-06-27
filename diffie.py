p = int(input("Enter prime number p: "))
g = int(input("Enter primitive root g: "))

a = int(input("Enter private key of A: "))
b = int(input("Enter private key of B: "))

A = (g ** a) % p
B = (g ** b) % p

key_A = (B ** a) % p
key_B = (A ** b) % p


print("Public key of A:", A)
print("Public key of B:", B)
print("Shared Key (A):", key_A)
print("Shared Key (B):", key_B)