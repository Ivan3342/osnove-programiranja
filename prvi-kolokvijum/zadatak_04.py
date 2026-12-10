#proveriti gresku koja je u toleranciji od samo pravilno izmerenih vrednosti

def prebroj_odgovarajuce(A, D):
    ispravna_merenja = []
    brojac = 0
    for merenje in A:
        if merenje != -999:
            ispravna_merenja.append(merenje)
        else:
            continue
    aritmeticka_sredina = sum(ispravna_merenja) / len(ispravna_merenja)
    for merenje in ispravna_merenja:
        if abs(aritmeticka_sredina - merenje) <= D:
            brojac += 1
    return brojac

test_niz = list(map(int, input().split()))
test_tolerancija = int(input())
print(prebroj_odgovarajuce(test_niz, test_tolerancija))