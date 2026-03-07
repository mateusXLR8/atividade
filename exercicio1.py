try:
    nota = float(input("Digite sua nota: "))
    if 10 < nota < 0:
        print("Sua nota não pode ser negativa e nem maior que 10.")
    if nota >= 6:
        print("Voce atingiu a nota mímina para a aprovação!")
    else:
        print("Voce não alcançou a nota mínima para a aprovação.")
except ValueError:
    print("Utilize apenas números.")