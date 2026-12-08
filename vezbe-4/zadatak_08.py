def nzd(a, b):
    domen = min(abs(a), abs(b))
    rezultat = 1
    for i in range(1, domen+1):
        if a%i==0 and b%i == 0:
            rezultat = i

    return rezultat

print(nzd(-15, 36))