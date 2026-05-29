import openpyxl
import sqlite3
conn = sqlite3.connect("pacientes.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS pacientes (
        codigo INTEGER PRIMARY KEY AUTOINCREMENT,
        Nome  TEXT,
        Idade  INTEGER,
        Cpf   TEXT,
        Sintomas  TEXT,
        Remedios  TEXT,
        Medico    TEXT
    )
""")
conn.commit()
while True:
    print("1-Cadastro")
    print("2-Lista de pacientes")
    print("3-Buscar pacientes")
    print("0-Sair")
    opcao = input("Escolha uma opcao:")
    if opcao == "1":
        print("Cadastrando paciente...")
        nome = input ("Digite o nome do paciente:")
        Idade = input("Digite a idade:")
        Cpf = input("Digte o CPF:")
        Sintomas = input("Digite os sintomas:")
        Remedios = input("Quais os remedios:")
        Medico = input("Quem atendeu:")
        cursor.execute("""
     INSERT INTO pacientes (Nome, Idade, Cpf, Sintomas, Remedios, Medico)
     VALUES (?, ?, ?, ?, ?, ?)
     """, (nome, Idade, Cpf, Sintomas, Remedios, Medico))
        conn.commit()
        print("Cadastrado com sucesso!!")
    
     

    elif opcao == "2":
        print("Listando pacientes...")
        cursor.execute("SELECT * FROM pacientes")
        pacientes = cursor.fetchall()
        for pacientes in pacientes:
            print("-" * 40)
            print(f"Codigo : {pacientes[0]}")
            print(f"Nome : {pacientes[1]}")
            print(f"Idade : {pacientes[2]}")
            print(f"Cpf : {pacientes[3]}")
            print(f"Sintomas : {pacientes[4]}")
            print(f"Remedios : {pacientes[5]}")
            print(f"Medico : {pacientes[6]}")
    elif opcao == "3":
        codigo = input("Digite o codigo do paciente: ")
        cursor.execute("SELECT * FROM pacientes WHERE codigo = ?", (codigo, ))
        paciente = cursor.fetchone()
        if paciente:
            print("-" * 40)
            print(f"Codigo : {paciente[0]}")
            print(f"Idade : {paciente[2]}")
            print(f"Cpf : {paciente[3]}")
            print(f"Sintomas : {paciente[4]}")
            print(f"Remedios : {paciente[5]}")
            print(f"Medico : {paciente[6]}")
        else:
            print("Buscando pacientes...")
            print("Paciente não encontrado!")
            
   
    elif opcao == "0":
        break
    else:
        print("Opcao invalida!!!")
       