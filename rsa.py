
def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d

# User Input
p = int(input("Enter p: "))
q = int(input("Enter q: "))
e = int(input("Enter e: "))
msg = int(input("Enter message: "))

n = p * q
phi = (p - 1) * (q - 1)

d = mod_inverse(e, phi)

c = (msg ** e) % n
m = (c ** d) % n

print("Encrypted:", c)
print("Decrypted:", m)




