usuario = input("Para criar seu login, crie seu nome de usuário: ").strip()
senha = input("Crie sua senha: ").strip()

cadastrado = {'usuario' : usuario, 'senha' : senha}

while True:
    entrar_usuario = input("Digite seu nome de usuário: ").strip()
    entrar_senha = input("Digite sua senha: ").strip()
    login = {'usuario' : entrar_usuario, 'senha': entrar_senha}
    if cadastrado == login:
        print("Login bem-sucedido")
        break
    else:
        print("Usuário ou senha incorretos")
        continue
