opc = int(input("""
            Menu
        1. Caixa
        2. Circulo
        3. Losango
        4. Sair
"""))

match opc:
    case 1:
        print("""]
            
            *************
            *           *
            *           *
            *           *
            *           *
            *************


""")
    case 2:
        print("""

            ***
          *     *
         *       *
         *       *
          *     *
            ***  
""")
    
    case 3:
        print("""

               *
              * *
             *   *
            *     *
             *   *
              * *
               *
""")
    
    case _:
        pass