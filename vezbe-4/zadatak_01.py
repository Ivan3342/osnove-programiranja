def indexMin(niz):
    minimum = niz[0]
    index = 0
    for i in range(len(niz)):
        if niz[i] < minimum:
            minimum = niz[i]
            index = i

    return index

print(indexMin([3, 2, 5, -1, 6, 7]))