gol = int(input("Podaj liczbę goli: "))
bonus = 0
pkt = gol * 10

if gol > 10:
    bonus += 15
elif gol > 5:
    bonus += 5

pkt += bonus
print(pkt)