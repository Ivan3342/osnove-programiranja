def rotirajNiz(niz, k):
    rotiran = niz.copy()
    n = len(niz)

    for i in range(k):
        poslednji = rotiran[-1]
        for i in range(n - 1, 0, -1):
            rotiran[i] = rotiran[i-1]
        rotiran[0] = poslednji

    print(niz)
    print(rotiran)

rotirajNiz([1,2,3,4,5,6], 4)