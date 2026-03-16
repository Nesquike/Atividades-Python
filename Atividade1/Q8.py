num = 0
while num < 1000 or num > 9999:
    num = int(input("Digite um numero de 4 digitos: "))
    if num < 1000 or num > 9999:
        print("Numero invalido")

mil = ((num // 1000) + 7) % 10
cen = (((num % 1000) // 100) + 7) % 10
dez = (((num %100) // 10) + 7) % 10
un = ((num % 10) + 7) % 10

print(dez,un,mil,cen)
