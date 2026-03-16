texto = input("Digite o texto para ser codificado: ")

chave = int(input("Digite a chave para a lógica de deslocamento do código: "))

codigo = ""

for i in texto:
    aux = chr((ord(i) - 97 + chave)%26 + 97)
    codigo += aux

print(codigo)