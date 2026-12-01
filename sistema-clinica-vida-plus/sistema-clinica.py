"""Este é um sistema simples de clínica hospitalar criado com o objetivo de cadastrar pacientes e organizar melhor
os seus dados"""

from pprint import pprint # Importar pprint para exibir dicionarios organizados.

pacientes = []
contador_pacientes = 0

while True:
    print("""
    === SISTEMA CLINICA VIDA+ ===
    1. Cadastrar paciente
    2. Ver estatísticas
    3. Buscar paciente
    4. Listar todos os pacientes
    5. Sair
    """)
    opcao = int(input("    Escolha uma opção: "))
    if opcao == 1:  # Cadastro de novo paciente com gerador automatico de "ID"
        contador_pacientes += 1
        nome = input("Nome do paciente: ")
        idade = int(input("Idade: "))
        telefone = input("Telefone: ")

        paciente = {  
            "id": contador_pacientes,
            "nome": nome,
            "idade": idade,
            "telefone": telefone
        }
        pacientes.append(paciente)
        print("Paciente cadastrado com sucesso!")

    elif opcao == 2:  # Cálculo e exibição de estatísticas da clínica
        if len(pacientes) == 0:
            print("Nenhum paciente cadastrado")
        else:
            media_idade = sum(p['idade'] for p in pacientes) / len(pacientes)
            mais_novo = min(pacientes, key=lambda p: p["idade"])
            mais_velho = max(pacientes, key=lambda p: p["idade"])
            print(f"Número de pacientes cadastrados: {contador_pacientes}\n")
            print(f"Idade média de todos os pacientes: {media_idade:.0f}\n")
            print(f"O paciente mais novo é {mais_novo['nome']}, e o mais velho é {mais_velho['nome']}\n")

    elif opcao == 3:  # Busca de paciente por nome (ignorando maiusculas/minusculas)
        encontrado = False
        busca_paciente = input("Digite o nome do paciente: ")
        
        for p in pacientes:
            if busca_paciente.lower() == p['nome'].lower():
                print(p)
                encontrado = True
        
        if not encontrado:
            print("Paciente não encontrado")
    
    elif opcao == 4:  # Exibição formatada de todos os pacientes cadastrados
        if len(pacientes) == 0:
            print("Nenhum paciente cadastrado")
        else:
            pprint(pacientes)

    elif opcao == 5:
        break
    