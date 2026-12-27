def zbir_cifara(broj):
	if broj == 0:
		return 0
	return broj % 10 + zbir_cifara(broj // 10)
	
n = int(input())
print(zbir_cifara(n))
