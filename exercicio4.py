try:
    nota = int(input("Avalie o filme com uma nota de 0 a 10: "))
    if 10 < nota < 0:
        print("A nota deve estar entre 0 e 10")
    if nota == 9 or nota == 10:
        print("Avaliação: Excelente!")
    if nota == 7 or nota == 8:
        print("Avaliação: Muito bom")
    if nota == 5 or nota == 6:
        print("Avaliação: Regular")
    if nota < 5:
        print("Avaliação: Ruim")
except ValueError:
    print("Use apenas números inteiros.")