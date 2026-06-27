def gcd(a, b):
    while b:
        a, b = b, a % b
    return a

def mod_inverse(e, phi):
    for d in range(1, phi):
        if (e * d) % phi == 1:
            return d

# User Input
p = int(input("Enter prime p: "))
q = int(input("Enter prime q: "))

n = p * q
phi = (p - 1) * (q - 1)

e = int(input("Enter public key e: "))

# Check validity
if gcd(e, phi) != 1:
    print("e must be coprime with phi(n)")
else:
    d = mod_inverse(e, phi)

    msg = int(input("Enter message (number): "))

    c = (msg ** e) % n
    m = (c ** d) % n

    print("Encrypted:", c)
    print("Decrypted:", m)