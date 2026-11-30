
# BUSCA E LISTAGEM DE CONTATOS


def buscar_contato(contatos):
    """Pesquisa contatos pelo nome e permite escolher um resultado."""
    print("\n=== BUSCAR CONTATO ===")

    nome = input("Nome: ").strip().lower()

    if not nome:
        print("Digite um nome para buscar.")
        return

    encontrados = []

    for contato in contatos:
        if nome in contato["nome"].lower():
            encontrados.append(contato)

    if len(encontrados) == 0:
        print("Nenhum contato encontrado!")
        return

    print("\n=== CONTATOS ENCONTRADOS ===")

    for numero, contato in enumerate(encontrados, start=1):
        print(f"{numero} - {contato['nome']} - {contato['telefone']}")

    while True:
        escolha = input(
            "\nDigite o número do contato que deseja visualizar (0 para cancelar): "
        ).strip()

        if escolha.isdigit():
            escolha = int(escolha)

            if escolha == 0:
                print("Busca cancelada.")
                return

            if 1 <= escolha <= len(encontrados):
                contato = encontrados[escolha - 1]
                break

        print("Opção inválida. Tente novamente.")

    print("\n=== CONTATO ENCONTRADO ===")
    print("Nome:", contato["nome"])
    print("Telefone:", contato["telefone"])
    print("E-mail:", contato["email"])
    print("Endereço:", contato["endereco"])
    print("Apelido:", contato["apelido"])
    print("Nascimento:", contato["nascimento"])
    print("Observações:", contato["observacoes"])


def listar_contatos(contatos):
    """Mostra todos os dados dos contatos cadastrados."""
    print("\n=== LISTA DE CONTATOS ===")

    if len(contatos) == 0:
        print("Nenhum contato cadastrado!")
    else:
        for contato in contatos:
            print("\n-------------------------")
            print("Nome:", contato["nome"])
            print("Telefone:", contato["telefone"])
            print("E-mail:", contato["email"])
            print("Endereço:", contato["endereco"])
            print("Apelido:", contato["apelido"])
            print("Nascimento:", contato["nascimento"])
            print("Observações:", contato["observacoes"])

    print("\n=== FIM DA LISTA ===")
