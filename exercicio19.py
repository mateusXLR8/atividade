from datetime import datetime

agora = datetime.today()

print(f"\nHoje é o {agora.month}º mês do ano e faltam {12 - agora.month} meses para acabar o ano.")