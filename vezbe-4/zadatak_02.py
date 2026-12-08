def indexMax(niz):
    maximum = niz[0]
    index = 0
    for i in range(1, len(niz)):
        if niz[i] > maximum:
            maximum = niz[i]
            index = i

    return index

print(indexMax([1, 2, 4, 7, 2, -14, 6]))