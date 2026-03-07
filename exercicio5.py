try:
    fidelidade = int(input("Deseja se cadastrar no programa de fidelidade? 1 para sim e 2 para não:\n"))
    if fidelidade == 1:
        nome = input("Digite seu nome para se cadastrar:")
        print(f"Cadastro realizado, {nome}")
    compra = float(input("Digite o valor da sua compra: "))
    if compra >= 100 and fidelidade == 1:
        print("Frete grátis aplicado!")
    else:
        print("Frete não disponível gratuitamente.")
except ValueError:
    print('Utilize apenas números.')