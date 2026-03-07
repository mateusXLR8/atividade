try:
    idade = int(input("Digite seu nome: "))
    if idade >= 15:
        print("Você pode participar do evento!")
except ValueError:
    print("Utilize apenas números inteiros.")