l = input("Podaj litere: ")
if l.isalpha():
    if l.isupper():
        print("Duża litera")
    else:
        print("Mała litera")
else:
    print("Nie jest literą")