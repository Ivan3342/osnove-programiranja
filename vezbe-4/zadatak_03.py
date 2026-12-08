def najbliziX(x, niz):
    najblizi = niz[0]
    for broj in niz:
        if abs(broj - x) < abs(najblizi - x):
            najblizi = broj

    return najblizi

print(najbliziX(3, [1, 5, 6, 4, 5, 6, 7, 3]))
