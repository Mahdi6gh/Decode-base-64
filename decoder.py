import base64
t=True
while t==True:
    a = input("------------------------ enter your base 64 code ------------------------ \n")
    print("\n")
    print(base64.b64decode(a))
    E=input("Press E to exit\n")
    E=E.upper()
    if E=="E":
        t=False