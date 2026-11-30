# ---------------------------------------------------------------
# 【PERSISTÊNCIA】⇒ Salva e carrega os contatos no arquivo TXT.
# ---------------------------------------------------------------

# 【CONFIGURAÇÃO】Define os campos armazenados de cada contato.
CAMPOS = [
    "nome",
    "telefone",
    "email",
    "endereco",
    "apelido",
    "nascimento",
    "observacoes"
]


# ---------------------------------------------------------------
# 【SALVAMENTO】⇒ Grava os contatos no arquivo TXT.
# ---------------------------------------------------------------

def salvar_contatos(contatos):
    """Salva todos os contatos no arquivo TXT."""

    # 1. Abrir o arquivo no modo de escrita.
    with open("contatos.txt", "w", encoding="utf-8") as arquivo:

        # 2. Percorrer todos os contatos cadastrados.
        for contato in contatos:
            dados = []

            # 3. Organizar os valores de cada campo.
            for campo in CAMPOS:
                valor = contato.get(campo, "")

                # 【REGRA】Substitui ponto e vírgula para não afetar a separação.
                valor = str(valor).replace(";", ",")
                dados.append(valor)

            # 4. Juntar os campos e gravar uma linha no arquivo.
            linha = ";".join(dados)
            arquivo.write(linha + "\n")


# ---------------------------------------------------------------
# 【CARREGAMENTO】⇒ Recupera os contatos salvos no arquivo TXT.
# ---------------------------------------------------------------

def carregar_contatos():
    """Carrega os contatos salvos no arquivo TXT."""

    contatos = []

    # 1. Tentar abrir o arquivo para leitura.
    try:
        with open("contatos.txt", "r", encoding="utf-8") as arquivo:

            # 2. Percorrer as linhas do arquivo.
            for linha in arquivo:
                if linha.strip() != "":
                    # 3. Separar os dados utilizando ponto e vírgula.
                    dados = linha.rstrip("\n").split(";")

                    # 4. Completar campos vazios, caso necessário.
                    while len(dados) < len(CAMPOS):
                        dados.append("")

                    # 5. Organizar os dados em um dicionário.
                    contato = {}

                    for i in range(len(CAMPOS)):
                        contato[CAMPOS[i]] = dados[i]

                    # 6. Adicionar o contato à lista principal.
                    contatos.append(contato)

    # 7. Se o arquivo não existir, retornar uma lista vazia.
    except FileNotFoundError:
        return []

    return contatos