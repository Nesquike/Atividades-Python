frase = input("Digite uma frase: ").lower()

contagem = 0

for i in frase:
    aux = ord(i) -97
    if aux == 0 or aux == 4 or aux == 8 or aux == 14 or aux == 20:
        contagem += 1

print(contagem)