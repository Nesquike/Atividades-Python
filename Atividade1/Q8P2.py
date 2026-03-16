while True:
    num = input("Digite um número de 4 dígitos: ")

    if num.isdigit() and len(num) == 4:
        break

    print("Número inválido")

num = int(num)

n1 = ((num // 1000) + 3) % 10
n2 = ((num % 1000) // 100 + 3) % 10
n3 = ((num % 100) // 10 + 3) % 10
n4 = ((num % 10) + 3) % 10

n1, n3 = n3, n1
n2, n4 = n4, n2

print(n1,n2,n3,n4)