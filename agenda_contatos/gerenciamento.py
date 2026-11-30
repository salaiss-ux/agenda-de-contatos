
# EDIÇÃO E EXCLUSÃO DE CONTATOS

from .cadastro import (
    ler_texto,
    ler_telefone,
    ler_email,
    ler_data,
    buscar_duplicado
)
from .arquivos import salvar_contatos


def escolher_contato(contatos, acao):
    """Pesquisa por nome e devolve a posição do contato escolhido.
    Devolve None se nada for encontrado ou se o usuário cancelar."""

    busca = input(f"Nome do contato que deseja {acao}: ").strip().lower()

    if not busca:
        print("Digite um nome para pesquisar.")
        return None

    encontrados = []

    for i, contato in enumerate(contatos):
        if busca in contato["nome"].lower():
            encontrados.append(i)

    if len(encontrados) == 0:
        print("Nenhum contato encontrado!")
        return None

    if len(encontrados) == 1:
        return encontrados[0]

    print("\nVários contatos encontrados:")

    for numero, i in enumerate(encontrados, start=1):
        print(f"  {numero}. {contatos[i]['nome']} - {contatos[i]['telefone']}")

    while True:
        escolha = input("Digite o número do contato (ou 0 para cancelar): ").strip()

        if escolha.isdigit() and 0 <= int(escolha) <= len(encontrados):
            if int(escolha) == 0:
                return None

            return encontrados[int(escolha) - 1]

        print("Opção inválida. Tente novamente.")


def editar_contato(contatos):
    """Altera os dados de um contato existente."""
    print("\n=== EDITAR CONTATO ===")

    indice = escolher_contato(contatos, "editar")

    if indice is None:
        return

    contato = contatos[indice]

    print("\n(Enter = manter o valor atual | '-' = apagar campo opcional)\n")

    # 1. Nome (obrigatório) - não pode repetir o nome de outro contato
    while True:
        nome = ler_texto("Nome", atual=contato["nome"])

        if buscar_duplicado(contatos, nome=nome, ignorar=indice) is None:
            break

        print("Já existe outro contato com esse nome.")

    # 2. Telefone (obrigatório) - não pode repetir o de outro contato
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

    # 3. Campos opcionais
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

    # 4. Atualizar os dados do contato
    contato["nome"] = nome
    contato["telefone"] = telefone
    contato["email"] = email
    contato["endereco"] = endereco
    contato["apelido"] = apelido
    contato["nascimento"] = nascimento
    contato["observacoes"] = observacoes

    salvar_contatos(contatos)

    print("Contato atualizado com sucesso!")


def excluir_contato(contatos):
    """Remove um contato da lista, após confirmação."""
    print("\n=== EXCLUIR CONTATO ===")

    indice = escolher_contato(contatos, "excluir")

    if indice is None:
        return

    contato = contatos[indice]

    confirmacao = input(
        f"Tem certeza que deseja excluir '{contato['nome']}'? (s/n): "
    ).strip().lower()

    if confirmacao == "s":
        del contatos[indice]
        salvar_contatos(contatos)

        print("Contato excluído com sucesso!")
    else:
        print("Exclusão cancelada.")
