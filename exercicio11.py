cofrinho = []

while True:
    try:
        num = float(input("digite valores para guardar no cofrinho (em reais). Digite 0 para ver o total economizado: "))
        cofrinho.append(num)
        if num == 0:
            print(f"O valor economizado foi: R${sum(cofrinho)} ")
            break
    except ValueError:
        print("Utilize apenas números inteiros")
        continue