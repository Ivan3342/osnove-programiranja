def zbir(n):
	if n == 0:
		return 0
	return n + zbir(n-1)

n = int(input())
print(zbir(n))
