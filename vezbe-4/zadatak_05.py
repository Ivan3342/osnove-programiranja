def pandan():
    slovo = input("Unesite slovo: ").strip()
    if slovo.isupper():
        print(slovo.lower())
    else:
        print(slovo.upper())

pandan()