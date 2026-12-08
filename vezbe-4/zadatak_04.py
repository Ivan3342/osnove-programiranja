def palindrom(rec):
    if rec == rec[::-1]:
        print(f"Rec {rec} jeste palindrom.")
    else:
        print(f"Rec {rec} NIJE palindrom.")

#primer gde uslov vazi
palindrom("racecar")
#primer gde uslov ne vazi
palindrom("cokolada")