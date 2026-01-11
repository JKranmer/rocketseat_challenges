contatos = []

def add_contato():
    # Função para adicionar contato
    contato = {}
    contato['nome'] = input("Digite o nome do contato: ")
    contato['telefone'] = input("Digite o telefone do contato: ")
    contato['email'] = input("Digite o email do contato: ")
    contato['favorito'] = False
    contatos.append(contato)
    print("Contato adicionado com sucesso!")

def list():
    # Função para listar contatos
    print("Lista de contatos:")
    for i, contato in enumerate(contatos, start=1):
        print(f"{i} - Nome: {contato['nome']}, Telefone: {contato['telefone']}, Email: {contato['email']}, Favorito: {'Sim' if contato['favorito'] else 'Não'}")

def mark_favorite():
    # Função para marcar/desmarcar contato como favorito
    list()
    idx = int(input("Digite o número do contato para marcar/desmarcar como favorito: ")) - 1
    if 0 <= idx < len(contatos):
        contatos[idx]['favorito'] = not contatos[idx]['favorito']
        status = "marcado como favorito" if contatos[idx]['favorito'] else "desmarcado como favorito"
        print(f"Contato {contatos[idx]['nome']} {status}.")
    else:
        print("Índice inválido.")
    print("Funcionalidade de marcar favorito ainda não implementada")

def update():
    # Função para editar contato
    list()
    idx = int(input("Digite o número do contato que deseja editar: ")) - 1
    if 0 <= idx < len(contatos):
        contato = contatos[idx]
        contato['nome'] = input(f"Digite o novo nome ({contato['nome']}): ") or contato['nome']
        contato['telefone'] = input(f"Digite o novo telefone ({contato['telefone']}): ") or contato['telefone']
        contato['email'] = input(f"Digite o novo email ({contato['email']}): ") or contato['email']
        print("Contato atualizado com sucesso!")
    else:
        print("Índice inválido.")
    print("Funcionalidade de editar contato ainda não implementada")

def delete():
    # Função para apagar contato
    list()
    idx = int(input("Digite o número do contato que deseja apagar: ")) - 1
    if 0 <= idx < len(contatos):
        contatos.pop(idx)
        print("Contato apagado com sucesso!")
    else:
        print("Índice inválido.")

def list_favorites():
    # Função para listar contatos favoritos
    print("Lista de contatos favoritos:")
    has_favorites = False
    for i, contato in enumerate(contatos, start=1):
        if contato['favorito']:
            print(f"{i} - Nome: {contato['nome']}, Telefone: {contato['telefone']}, Email: {contato['email']}")
            has_favorites = True
    if not has_favorites:
        print("Nenhum contato favorito encontrado.")

def exit():
    # Função para sair do programa
    print("Saindo do programa...")
    return True

def opcao_invalida():
    # Função para opção inválida
    print("Opção inválida. Tente novamente.")

# Dicionário que mapeia as opções para as funções (simulando switch)
menu_opcoes = {
    "1": add_contato,
    "2": list,
    "3": mark_favorite,
    "4": update,
    "5": delete,
    "6": list_favorites,
    "7": exit
}

while True:
    print("\n Menu da Agenda de Contatos \n")

    print("1 - Adicionar Contato")
    print("2 - Listar Contatos")
    print("3 - Marcar/Desmarcar Contato como Favorito")
    print("4 - Editar Contato")
    print("5 - Apagar Contato")
    print("6 - Listar Contatos Favoritos")
    print("7 - Sair")

    escolha = input("\nEscolha uma opção: ")

    # Usando get() com valor padrão para simular switch/case
    funcao = menu_opcoes.get(escolha, opcao_invalida)

    # Executa a função correspondente
    resultado = funcao()

    # Se a função retornar True (caso da função sair), quebra o loop
    if resultado:
        break

print("Programa encerrado.")
