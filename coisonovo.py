import os
ARQUIVOS_FINANCAS = "financas.txt"
def carregar_financas():
    lista = []
    if not os.path.exists(ARQUIVOS_FINANCAS):
        return lista
    with open(ARQUIVOS_FINANCAS, "r", encoding="utf-8") as f:
        for linha in f:
            if linha.strip():
                dados =linha.strip().split(";")
                transacao = {
                    "descricao": dados[0],
                    "valor": float(dados[1]),
                    "tipo": dados[2]
                }
                lista.append(transacao)
    return lista
def salvar_financas(lista):
    with open(ARQUIVOS_FINANCAS, "w", encoding="utf-8") as f:
        for t in lista:
            linha = f"{t['descricao']};{t['valor']};{t['tipo']}\n"
            f.write(linha)
transacoes = carregar_financas()
while True:
    print("\n--- Gerenciador De Financas ---")
    print("1. Anotar ganho (Entrada)")
    print("2. Anotar gasto (Saida)")
    print("3. Ver estrato e Saldo Atual")
    print("4. Previsao De investimento")
    print("5. Salvar e Sair")

    opcao = input("Escolha uma opcao: ")

    if opcao == "1":
        desc = input("Descricao do ganho (ex: Mesada, Trabalho): ")
        valor = float(input("Valor: R$ "))
        transacoes.append({"descricao": desc, "valor": valor, "tipo": "Ganho"})
        print("Ganho anotado!")
    elif opcao == "2":
        desc = input("Descricao de gasto (ex: Lanche,  Jogo):")
        valor = float(input("Valor: R$ "))
        transacoes.append({"descricao": desc, "valor": valor, "tipo": "Gasto"})
        print("Gasto anotado!")
    elif opcao == "3":
        print("\n---EXTRATO ---")
        Saldo = 0.0
        for t in transacoes:
            if t['tipo'] == "Ganho":
                Saldo += t['valor']
                print(f"[+] {t['descricao']}: R$ {t['valor']}:.2f")
            else:
                Saldo -= t['valor']
                print(f"[-] {t['descricao']}: R$ {t['valor']:.2f}")
        print(f"\nSaldo Atual: R$ {Saldo:.2f}")
    elif opcao == "4":
        print("\n--- PREVISÂO DE INVESTIMENTO ---")
        meta_mensal = float(input("Quanto voce consegue guardar por mes? R$ "))
        meses = int(input("Por quantos meses quer simular? "))
        
        total_guardado = meta_mensal * meses
        print(f"Em {meses} meses, guardando R$ {meta_mensal:.2f} por mes, voce tera: R$ {total_guardado:.2f}")
    elif opcao == "5":
        salvar_financas(transacoes)
        print("Dados financeiros salvos com sucesso! Até logo!")
        break
    else:
        print("Opcao invalida!!") 