#while True petljom ispisati koliko dana je potrebno skupiti novac da se stigne do cilja

cena = int(input())
brojac = 0
suma = 0

while True:
    if suma < cena:
        unos = int(input())
        suma += unos
        brojac += 1
    else:
        break

print(brojac)
print(abs(suma - cena))    