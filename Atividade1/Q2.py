num = input("Digite um numero: ")
base = int(input("Digite a base sendo ela 8, 10 ou 16: "))

opc = int(input("""
            Menu
        1. Decimal
        2. Octadecimal
        3. Hexadecimal

"""))

decimal = int(num, base)

match opc:
    case 1:
        print(decimal)
    
    case 2:
        print(oct(decimal))
    
    case 3:
        print(hex (decimal))