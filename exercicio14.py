nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))
if idade >= 18:
    print(f"Acesso liberado para {nome}")
else:
    print(f"Acesso negado para {nome}")