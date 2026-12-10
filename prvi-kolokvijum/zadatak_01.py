#Parking sistem, ako je trajanje parkinga manje od 15 minuta, onda je besplatno, ako je duze od 5h dobija se popust od 20%, svaki zapoceti sat je po 60 dinara, prvi je 100.

minuti = int(input())
cena = 0.0

if minuti > 15:
    sati = minuti // 60
    cena = 100 + (sati * 60)
    if sati >= 5 and minuti % 60 != 0:
        cena = cena * 0.8

print(cena)