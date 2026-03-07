numeros = []

while True:
    try:
        num = int(input("Coloque um número: "))
        numeros.append(num)
        if len(numeros) == 5:
            print(f"A soma dos 5 números é: {sum(numeros)}")
            break
    except ValueError:
        print("Utilize apenas números inteiros")
        continue