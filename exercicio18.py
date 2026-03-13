from datetime import datetime


agora = datetime.today()



if 4 <= agora.hour < 12:
    print(f"\nHoras exatas: {agora.hour} horas e {agora.minute} minutos.\n"
          "Bom dia!\n")
elif agora.hour < 18:
    print(f"\nHoras exatas: {agora.hour} horas e {agora.minute} minutos.\n"
          "Boa tarde!\n")
else:
    print(f"\nHoras exatas: {agora.hour} horas e {agora.minute} minutos.\n"
          "Boa noite!\n")