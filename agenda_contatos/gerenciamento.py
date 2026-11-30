
# ---------------------------------------------------------------
# 【IMPORTAÇÕES】⇒ Funções utilizadas neste módulo.
# ---------------------------------------------------------------

from .cadastro import (
    ler_texto,
    ler_telefone,
    ler_email,
    ler_data,
    buscar_duplicado
)

from .arquivos import salvar_contatos


# ---------------------------------------------------------------
# 【SELEÇÃO】⇒ Pesquisa e identifica o contato desejado.
# ---------------------------------------------------------------

def escolher_contato(contatos, acao):
    """Pesquisa por nome e devolve a posição do contato escolhido.
    Devolve None se nada for encontrado ou se o usuário cancelar."""

    # 1. Receber o nome ou parte do nome para pesquisar.
    busca = input(f"Nome do contato que deseja {acao}: ").strip().lower()

    # 【REGRA】Não permite realizar uma pesquisa vazia.
    if not busca:
        print("Digite um nome para pesquisar.")
        return None

    encontrados = []

    # 2. Procurar contatos que contenham o texto informado.
    for i, contato in enumerate(contatos):
        if busca in contato["nome"].lower():
            encontrados.append(i)

    # 【REGRA】Encerra a operação se nenhum contato for encontrado.
    if len(encontrados) == 0:
        print("Nenhum contato encontrado!")
        return None

    # 【REGRA】Retorna diretamente quando existe apenas um resultado.
    if len(encontrados) == 1:
        return encontrados[0]

    print("\nVários contatos encontrados:")

    # 3. Exibir os resultados com numeração.
    for numero, i in enumerate(encontrados, start=1):
        print(f"  {numero}. {contatos[i]['nome']} - {contatos[i]['telefone']}")

    # 4. Permitir escolher um contato ou cancelar.
    while True:
        escolha = input(
            "Digite o número do contato (ou 0 para cancelar): "
        ).strip()

        if escolha.isdigit() and 0 <= int(escolha) <= len(encontrados):
            if int(escolha) == 0:
                return None

            return encontrados[int(escolha) - 1]

        print("Opção inválida. Tente novamente.")


# ---------------------------------------------------------------
# 【EDIÇÃO】⇒ Altera os dados de um contato existente.
# ---------------------------------------------------------------

def editar_contato(contatos):
    """Altera os dados de um contato existente."""

    print("\n=== EDITAR CONTATO ===")

    # 1. Localizar o contato que será editado.
    indice = escolher_contato(contatos, "editar")

    if indice is None:
        return

    contato = contatos[indice]

    print("\n(Enter = manter o valor atual | '-' = apagar campo opcional)\n")

    # 2. Nome obrigatório - não pode repetir o nome de outro contato.
    while True:
        nome = ler_texto("Nome", atual=contato["nome"])

        if buscar_duplicado(contatos, nome=nome, ignorar=indice) is None:
            break

        print("Já existe outro contato com esse nome.")

    # 3. Telefone obrigatório - não pode repetir o de outro contato.
    while True:
        telefone = ler_telefone(atual=contato["telefone"])

        existente = buscar_duplicado(
            contatos,
            telefone=telefone,
            ignorar=indice
        )

        if existente is None:
            break

        print(f"Esse telefone já pertence a: {existente['nome']}.")

    # 4. Receber os campos opcionais.
    email = ler_email(atual=contato["email"])

    endereco = ler_texto(
        "Endereço (Opcional)",
        obrigatorio=False,
        atual=contato["endereco"]
    )

    apelido = ler_texto(
        "Apelido (Opcional)",
        obrigatorio=False,
        atual=contato["apelido"]
    )

    nascimento = ler_data(atual=contato["nascimento"])

    observacoes = ler_texto(
        "Observações (Opcional)",
        obrigatorio=False,
        atual=contato["observacoes"]
    )

    # 5. Atualizar os dados do contato.
    contato["nome"] = nome
    contato["telefone"] = telefone
    contato["email"] = email
    contato["endereco"] = endereco
    contato["apelido"] = apelido
    contato["nascimento"] = nascimento
    contato["observacoes"] = observacoes

    # 6. Salvar as alterações no arquivo TXT.
    salvar_contatos(contatos)

    print("Contato atualizado com sucesso!")


# ---------------------------------------------------------------
# 【EXCLUSÃO】⇒ Remove um contato após confirmação.
# ---------------------------------------------------------------

def excluir_contato(contatos):
    """Remove um contato da lista, após confirmação."""

    print("\n=== EXCLUIR CONTATO ===")

    # 1. Localizar o contato que será excluído.
    indice = escolher_contato(contatos, "excluir")

    if indice is None:
        return

    contato = contatos[indice]

    # 2. Solicitar confirmação antes de excluir.
    confirmacao = input(
        f"Tem certeza que deseja excluir '{contato['nome']}'? (s/n): "
    ).strip().lower()

    # 3. Excluir e salvar somente se o usuário confirmar.
    if confirmacao == "s":
        del contatos[indice]
        salvar_contatos(contatos)

        print("Contato excluído com sucesso!")

    else:
        print("Exclusão cancelada.")
