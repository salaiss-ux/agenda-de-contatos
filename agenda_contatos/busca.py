
# ---------------------------------------------------------------
# 【IMPORTAÇÕES】⇒ Bibliotecas e funções utilizadas neste módulo.
# ---------------------------------------------------------------

# Este módulo utiliza os contatos recebidos pela função principal.


# ---------------------------------------------------------------
# 【BUSCA】⇒ Pesquisa contatos pelo nome e permite escolher um resultado.
# ---------------------------------------------------------------

def buscar_contato(contatos):
    """Pesquisa contatos pelo nome e permite escolher um resultado."""

    print("\n=== BUSCAR CONTATO ===")

    # 1. Receber o nome ou parte do nome que será pesquisado.
    nome = input("Nome: ").strip().lower()

    # 【REGRA】Não permite realizar uma busca vazia.
    if not nome:
        print("Digite um nome para buscar.")
        return

    encontrados = []

    # 2. Procurar contatos que contenham o texto informado.
    for contato in contatos:
        if nome in contato["nome"].lower():
            encontrados.append(contato)

    # 【REGRA】Encerra a busca quando nenhum contato é encontrado.
    if len(encontrados) == 0:
        print("Nenhum contato encontrado!")
        return

    print("\n=== CONTATOS ENCONTRADOS ===")

    # 3. Exibir os contatos encontrados com numeração.
    for numero, contato in enumerate(encontrados, start=1):
        print(f"{numero} - {contato['nome']} - {contato['telefone']}")

    # 4. Permitir que o usuário escolha um contato ou cancele.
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

    # 5. Exibir todos os dados do contato escolhido.
    print("\n=== CONTATO ENCONTRADO ===")
    print("Nome:", contato["nome"])
    print("Telefone:", contato["telefone"])
    print("E-mail:", contato["email"])
    print("Endereço:", contato["endereco"])
    print("Apelido:", contato["apelido"])
    print("Nascimento:", contato["nascimento"])
    print("Observações:", contato["observacoes"])


# ---------------------------------------------------------------
# 【LISTAGEM】⇒ Exibe todos os contatos cadastrados.
# ---------------------------------------------------------------

def listar_contatos(contatos):
    """Mostra todos os dados dos contatos cadastrados."""

    print("\n=== LISTA DE CONTATOS ===")

    # 1. Verificar se existem contatos cadastrados.
    if len(contatos) == 0:
        print("Nenhum contato cadastrado!")

    else:
        # 2. Percorrer e exibir os dados de cada contato.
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
