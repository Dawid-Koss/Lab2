x = int(input("Podaj liczbę zdobytych pkt: "))

if x > 80:
    print("Zaliczyłeś w terminie 0")
elif x >= 50 and x <= 80:
    print("Zdane, możesz poprawic")
else:
    print("Musisz poprawić!")