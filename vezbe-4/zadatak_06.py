def prestupna():
    godina = int(input("Unesite godinu: ").strip())

    if godina % 400 == 0 or ( godina % 4 == 0 and godina % 100 != 0 ):
        print(f"Godina {godina} je prestupna.")
    else:
        print(f"Godina {godina} nije prestupna.")

prestupna()