livros = []
while True:
    print("1-Cadastras livro")
    print("2-Listar livro")
    print("3-Emprestar livro")
    print("4-Devolver livro")
    print("5-Salvar")
    print("0-Sair")
    opcao = input("Escolha uma opção:")
    if opcao == "1": 
        print("Cadastrando livro...")
        codigo = len(livro) + 1
        nome = input("Digite o nome do livro:")
        Autor = input("Nome do Autor:")
        print("Cadastrado com sucesso!")
        novo_livro  = {
            "codigo": codigo,
            "titulo": nome,
            "autor": Autor,
            "disponivel": True,
        }
        livros.append(novo_livro)
    
    elif opcao == "2":
        print("Listando livro...")
        for livro in livros:
            print(f"Codigo: {livro['codigo']}")
            print(f"Titulo: {livro['titulo']}")
            print(f"Autor: {livro['autor']}")

            if livro['disponivel'] == True :
                print("Status:disponivel")
            else:
                print("Status:emprestado")
            print("-" * 20)
    elif opcao == "3":
        codigo_desejado = int(input("Codigo do livro para emprestimo: "))
        for livro in livros:
            if livro['codigo'] == codigo_desejado:
                if livro['disponivel'] == True:
                    livro['disponivel'] == False
                    print("Livro emprestado com sucesso!!")
                else:
                    print("Livro indisponivel")
    elif opcao == "4":
        codigo_desejado = int(input("Codigo do livro para devolucao: "))
        for livro in livros:
            if livro['codigo'] == codigo_desejado:
                if livro['disponivel'] == False:
                    livro['disponivel'] == True
                    print("Livro devolvido com sucesso!")
                else:
                    print("Esse livro já foi devolvido")
    elif opcao == "5":
        with open("livros.txt", "w") as ficheiro:
            for livro in livros:
                linha = f"{livro['codigo']},{livro['titulo']},{livro['autor']},{livro['disponivel']}\n"
                ficheiro.write(linha)
        
        print("Dados salvos com sucesso!")
    elif opcao == "0":
        break
    else:
        print("Opção invalida!!!!")

