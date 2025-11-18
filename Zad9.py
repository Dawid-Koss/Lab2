txt = str(input("Podaj tekst"))

if txt.isalpha():
    x = txt.swapcase()
    print(x)
else:
    print("txt zawiera inne znaki niz litery")