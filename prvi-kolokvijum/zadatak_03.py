def ukloni_duplikate(s):
    cist = s[0]
    for i in range(1, len(s)):
        if s[i-1] != s[i]:
            cist += s[i]

    return cist

test = ukloni_duplikate("aaabbcaaab")
print(test)