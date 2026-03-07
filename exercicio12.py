lista = []
while True:
    try:
        voto = int(input("""Escolha entre:
1. Pizza
2. Hambúrguer
3. Sair\n"""))
        match voto:
            case 1:
                lista.append("pizza")
            case 2:
                lista.append("hamburguer")
            case 3:
                pizza = lista.count("pizza")
                hamburguer = lista.count('hamburguer')
                print(f"Pizza recebeu {pizza} votos\n"
                      f"Hambúrguer recebeu {hamburguer} votos.")
                break
            case _:
                print("Escolha uma opçao válida")
    except ValueError:
        print("Digite um valor válido")
        continue