from datetime import datetime

agora = datetime.today()

nome = input("\nAssine seu nome: ")

print(agora.strftime(f"\nAssinatura gerada por {nome} em %d de %B de %Y às %H:%M\n"))