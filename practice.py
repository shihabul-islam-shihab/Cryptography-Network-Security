p=int(input("Value of p="))
g=int(input("Value of g="))
a=int(input("Value of a="))
b=int(input("Value of b="))


A= (g**a)%p
B=(g**b)%p

keyA= (B**a)%p
keyB= (A**b)%p

print("Shared key A=",keyA)

print("Shared key B=",keyB)
