def ostatak(a, b):
    while a-b>=0:
        a=a-b
    return a

(a,b) = map(int, input().split())
print(ostatak(a,b))