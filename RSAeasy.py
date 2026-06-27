
def mod(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d


p = 3
q = 11
e = 3
msg = 7

n = p * q
phi = (p-1)*(q-1)

d = mod(e, phi)

c = (msg ** e) % n
m = (c ** d) % n

print("Encrypted:", c)
print("Decrypted:", m)



