nome1 = input("Insira o primeiro nome: ").lower().strip()
nome2 = input("Insira o segundo nome: ").lower().strip()
if nome1 == "" or nome2 == "":
    print("O nome não pode estar vazio")
if nome1 == nome2:
    ""
else:
    print("Os nomes digitados são diferentes.")
