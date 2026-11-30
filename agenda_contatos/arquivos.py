# MANIPULAÇÃO DE ARQUIVOS
# Responsável por salvar e carregar os contatos no arquivo TXT.

# 1. Definir os campos que serão armazenados de cada contato
CAMPOS = [
    "nome",
    "telefone",
    "email",
    "endereco",
    "apelido",
    "nascimento",
    "observacoes"
]


def salvar_contatos(contatos):
    """Salva todos os contatos no arquivo TXT."""

    # 2. Abrir o arquivo no modo de escrita
    with open("contatos.txt", "w", encoding="utf-8") as arquivo:

        # 3. Percorrer todos os contatos cadastrados
        for contato in contatos:
            dados = []

            # 4. Organizar os valores de cada campo
            for campo in CAMPOS:
                valor = contato.get(campo, "")

                # Substituir ponto e vírgula para não atrapalhar a separação
                valor = str(valor).replace(";", ",")
                dados.append(valor)

            # 5. Juntar os campos e gravar uma linha no arquivo
            linha = ";".join(dados)
            arquivo.write(linha + "\n")


def carregar_contatos():
    """Carrega os contatos salvos no arquivo TXT."""

    contatos = []

    # 6. Tentar abrir o arquivo para leitura
    try:
        with open("contatos.txt", "r", encoding="utf-8") as arquivo:

            # 7. Percorrer as linhas do arquivo
            for linha in arquivo:
                if linha.strip() != "":
                    # Separar os dados utilizando ponto e vírgula
                    dados = linha.rstrip("\n").split(";")

                    # 8. Completar campos vazios, caso necessário
                    while len(dados) < len(CAMPOS):
                        dados.append("")

                    # 9. Organizar os dados em um dicionário
                    contato = {}

                    for i in range(len(CAMPOS)):
                        contato[CAMPOS[i]] = dados[i]

                    # 10. Adicionar o contato à lista principal
                    contatos.append(contato)

    # 11. Se o arquivo não existir, retornar uma lista vazia
    except FileNotFoundError:
        return []

    return contatos