import os
import json

def carregar_dados():
    if not os.path.exists("dados.json"):
        return {"alunos": [], "professores": []}

    with open("dados.json","r", encoding="utf-8") as arquivo:
        return json.load(arquivo)
    
def salvar_dados(dados):
    with open ("dados.json", "w", encoding="utf-8") as arquivo:
        json.dump(dados, arquivo, indent=4, ensure_ascii=False)

# CREATE
def criar_pessoa(grupo, nome, idade):
    dados = carregar_dados()

    if grupo not in dados:
        print("Grupo inválido!")
        return

    novo_id = 1
    if dados[grupo]:
        novo_id = dados[grupo][-1]["id"] + 1

    pessoa = {
        "id" : novo_id,
        "nome": nome,
        "idade": idade
    }

    dados[grupo].append(pessoa)
    salvar_dados(dados)

    print("Pessoa cadastrada com sucesso")

# READ (todos)
def listar_pessoas():
    dados = carregar_dados()

    for grupo in dados:
        print(f"\n--- {grupo.upper()} ---")
        for pessoa in dados[grupo]:
            print(f"ID: {pessoa['id']} | Nome: {pessoa['nome']} | Idade: {pessoa['idade']}")

# READ (por grupo)
def listar_por_grupo(grupo):
    dados = carregar_dados()

    if grupo not in dados:
        print("Grupo inválido!")
        return

    for pessoa in dados[grupo]:
        print(f"ID: {pessoa['id']} | Nome: {pessoa['nome']} | Idade: {pessoa['idade']}")

# UPDATE
def atualizar_pessoa(grupo, id, novo_nome, nova_idade):
    dados = carregar_dados()

    for pessoa in dados.get(grupo, []):
        if pessoa["id"] == id:
            pessoa["nome"] = novo_nome
            pessoa["idade"] = nova_idade
            salvar_dados(dados)
            print("Pessoa atualizada com sucesso!")
            return
        
    print("ID não encontrado.")

# DELETE
def deletar_pessoa(grupo, id):
    dados = carregar_dados()

    nova_lista = [pessoa for pessoa in dados.get(grupo, []) if pessoa["id"] != id]

    dados[grupo] = nova_lista
    salvar_dados(dados)

    print("Pessoa removida (se existia).")

# MENU
while True:
    print("\n1 - Cadastrar")
    print("2 - Listar todos")
    print("3 - Listar por grupo")
    print("4 - Atualizar")
    print("5 - Deletar")
    print("0 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        grupo = input("Grupo (alunos/professores): ")
        nome = input("Nome: ")
        idade = int(input("Idade: "))
        criar_pessoa(grupo, nome, idade)
    
    elif opcao == "2":
        listar_pessoas()
    
    elif opcao == "3":
        grupo = input("Grupo: ")
        listar_por_grupo(grupo)
    
    elif opcao == "4":
        grupo = input("Grupo: ")
        id = int(input("ID: "))
        nome = input("Novo nome: ")
        idade = int(input("Nova idade: "))
        atualizar_pessoa(grupo, id, nome, idade)
    
    elif opcao == "5":
        grupo = input("Grupo: ")
        id = int(input("ID: "))
        deletar_pessoa(grupo, id)
    
    elif opcao == "0":
        break

    else:
        print("Opção inválida!\n")