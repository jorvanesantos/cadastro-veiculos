'''    TEXTO EXPLICATIVO - CADASTRO DE VEÍCULOS

Tema escolhido:
Cadastro de Veículos.

    Descrição do sistema: O sistema desenvolvido tem como objetivo realizar o cadastro de veículos utilizando a linguagem Python. Ele funciona através de um 
menu no terminal, onde o usuário pode cadastrar novos veículos, listar todos os veículos registrados, buscar um veículo 
pelo seu ID, atualizar informações e excluir registros. Os dados dos veículos são armazenados em um arquivo JSON, garantindo que 
as informações não sejam perdidas ao fechar o programa.

   Cada veículo cadastrado possui um identificador único (ID), modelo, placa e ano. O ID é gerado automaticamente pelo sistema no momento do cadastro.
Aplicação do CRUD:
O conceito de CRUD foi aplicado da seguinte forma no sistema:

    Create (Criar): A função criar() permite cadastrar um novo veículo, solicitando ao usuário as informações necessárias e salvando os dados no arquivo JSON.

    Read (Ler):  As funções listar() e ler() permitem visualizar todos os veículos cadastrados ou consultar um veículo específico a partir do seu ID.
Update (Atualizar):
A função atualizar() possibilita alterar os dados de um veículo já cadastrado, mantendo as informações que o usuário não deseja modificar.

    Delete (Deletar):  A função deletar() remove um veículo do sistema com base no ID informado, atualizando o arquivo JSON após a exclusão.
Dessa forma, o sistema utiliza corretamente listas, dicionários e arquivos JSON para implementar todas as operações básicas de um CRUD.'''




import json,os
ARQUIVO = "veiculos.json"

def carregar():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    return []



def salvar(lista):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(lista, f, indent=4, ensure_ascii=False)


def listar(lista):
    if not lista:
        print("Nenhum veículo cadastrado.")
        return
    print("---"*19)
    print(f"           ====== VEICULOS CADASTRADO ======")
    print("---"*19)
    for v in lista:
        print(f"Id: {v["id"]} / MODELO: {v["modelo"]} / PLACA: {v["placa"]} / ANO: {v["ano"]}")
    print("---"*19)



def criar(lista):
    placa = input("Placa: ").upper()
    modelo = input("Modelo: ").upper()
    ano = input("Ano: ").upper()
    if placa == "" or modelo == "" or ano == "":
        print("Todos os campos são obrigatórios.")
        return

    novo_id = len(lista) + 1
    veiculo = {
        "id": novo_id,
        "placa": placa,
        "modelo": modelo,
        "ano": ano
    }

    lista.append(veiculo)
    salvar(lista)
    print("Veículo cadastrado com sucesso!")



def ler(lista):
    try:
        id_busca = int(input("Digite o ID: "))
    except:
        print("ID inválido.")
        return

    for v in lista:
        if v["id"] == id_busca:
            print(v)
            return

    print("Veículo não encontrado.")



def atualizar(lista):
    try:
        id_busca = int(input("Digite o ID: "))
    except:
        print("ID inválido.")
        return

    for v in lista:
        if v["id"] == id_busca:
            edita_modelo = input("Novo modelo (Enter para manter): ").upper()
            edita_placa = input("Nova placa (Enter para manter): ").upper()
            edita_ano = input("Novo ano (Enter para manter): ").upper()

            if edita_modelo != "":
                v["modelo"] = edita_modelo
            if edita_ano != "":
                v["ano"] = edita_ano
            if edita_placa != "":
                v["placa"] = edita_placa
            salvar(lista)
            print("Veículo atualizado.")
            return

    print("Veículo não encontrado.")



def deletar(lista):
    try:
        id_busca = int(input("Digite o ID: "))
    except:
        print("ID inválido.")

    for v in lista:
        if v["id"] == id_busca:
            lista.remove(v)
            salvar(lista)
            print("Veículo removido.")
            return

    print("Veículo não encontrado.")


def menu():
    lista = carregar()
    print(f"--"*20)
    print(f"     === CADASTRO DE VEICULOS ===")
    print(f"--"*20)
    while True:
        print("""
1 - Listar
2 - Cadastrar
3 - Ler por ID
4 - Atualizar
5 - Deletar
0 - Sair
""")    
        op = input("Opção:")
        if op == "1":
            listar(lista)
        elif op == "2":
            criar(lista)
        elif op == "3":
            ler(lista)
        elif op == "4":
            atualizar(lista)
        elif op == "5":
            deletar(lista)
        elif op == "0":
            print("Saindo...")
            break
        else:
            print("Opção inválida.")


menu()
