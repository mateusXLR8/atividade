lista_contatos = []

while True:
    try:
        menu = int(input("Escolha apenas o numero referente a ação para continuar:\n"
                    "1 - Adicionar um contato\n"
                    "2 - Buscar um contato\n"  
                    "3 - Remover um contato\n"   
                    "4 - Listar contatos\n"
                    "5 - Sair\n"))
    except ValueError:
        print("Isso não é um número\n")
        continue
    
    match menu:  
        case 1:
            nome = input("Nome: ").lower()
            telefone = input("Telefone: ")
            print("\nContato adicionado!\n")
            contato = {'nome' : nome, 'telefone' : telefone}
            lista_contatos.append(contato)
            
        case 2:
            if not lista_contatos:
                print ("\nNenhum contato cadastrado\n")
            else:
                nome = input("\nDigite um contato para buscar: ").lower()
                for contato in lista_contatos:
                    
                    if contato['nome'] == nome:
                        print(f"Nome: {contato['nome']}")
                        print(f"Telefone: {contato['telefone']}\n")
                        break
                else: 
                    print("\nNão encontrado\n")
                        
        case 3:
            if not lista_conatatos:
                print ("\nNenhum contato cadastrado\n")
            else:
                nome = input("\nDigite um contato que deseja excluir: ").lower()
                for contato in lista_contatos:
                    
                    if contato['nome'] == nome:
                        lista_contatos.remove(contato)
                        print("\nContato excluido\n")
                        break
                    else:
                        print("\nNão encontrado\n")
                
        case 4:
            if not lista_contatos:
                print ("\nNenhum contato cadastrado\n")
            else:
                for contato in lista_contatos:
                    print(f"Nome: {contato['nome']}")
                    print(f"Telefone: {contato['telefone']}\n")
                    
        case 5:
            confirmar = (input("\nDeseja sair? S para sim e N para não\n")).lower()
            if confirmar == ("s"):
                break
            elif confirmar == ("n"):
                ""
            else:
                print("Use apenas S para sim e N para não.\n")
                
        case _:
            print("Digite um valor valido\n")
        
            
    


    