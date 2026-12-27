def proizvod(a, b):
	if b == 0:
		return 0
	return a + proizvod(a, b-1)

m = int(input())
n = int(input())

print(proizvod(m, n))
