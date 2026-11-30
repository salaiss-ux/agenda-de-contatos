
# ---------------------------------------------------------------
# 【IMPORTAÇÕES】⇒ Bibliotecas e funções utilizadas neste módulo.
# ---------------------------------------------------------------

from datetime import date, datetime
from .arquivos import salvar_contatos


# ---------------------------------------------------------------
# 【VALIDAÇÕES】⇒ Define as regras para os dados dos contatos.
# ---------------------------------------------------------------

# 【REGRA】Filtra o texto, deixando apenas os números.
def apenas_digitos(texto):
    resultado = ""

    for caractere in texto:
        if caractere.isdigit():
            resultado += caractere

    return resultado


# 【REGRA】Checa caracteres permitidos e quantidade de dígitos.
# Aceita telefones com 10 dígitos (fixo) ou 11 dígitos (celular).
def telefone_valido(telefone):
    for caractere in telefone:
        if not caractere.isdigit() and caractere not in "()- ":
            return False

    return len(apenas_digitos(telefone)) in (10, 11)


# 【REGRA】Se não tiver EXATAMENTE 1 "@", invalide!
def email_valido(email):
    if " " in email or email.count("@") != 1:
        return False

    # 【REGRA】Separa o usuário e o domínio do e-mail.
    usuario, dominio = email.split("@")

    return (
        bool(usuario)
        and "." in dominio
        and not dominio.startswith(".")
        and not dominio.endswith(".")
        and ".." not in dominio
        and len(dominio.rsplit(".", 1)[-1]) >= 2
    )


# 【REGRA】Interpreta a data e devolve um objeto date ou None.
# Aceita os formatos DD/MM/AAAA, DD-MM-AAAA e DDMMAAAA.
def parse_data(texto):
    limpo = texto.strip().replace("-", "/")

    # 【REGRA】Converte DDMMAAAA para o formato DD/MM/AAAA.
    if "/" not in limpo and len(limpo) == 8 and limpo.isdigit():
        limpo = f"{limpo[:2]}/{limpo[2:4]}/{limpo[4:]}"

    try:
        data = datetime.strptime(limpo, "%d/%m/%Y").date()

    except ValueError:
        return None

    # 【REGRA】Não aceita datas anteriores a 1900 ou futuras.
    if not (1900 <= data.year and data <= date.today()):
        return None

    return data


# 【REGRA】Checa se a data é válida.
def data_valida(texto):
    return parse_data(texto) is not None


# 【REGRA】Checa se já existe um contato com o mesmo nome ou telefone.
# O parâmetro ignorar permite desconsiderar o próprio contato durante a edição.
def buscar_duplicado(contatos, nome=None, telefone=None, ignorar=None):
    digitos_telefone = apenas_digitos(telefone) if telefone else ""

    for i, contato in enumerate(contatos):

        # 【REGRA】Ignora o contato que está sendo editado.
        if i == ignorar:
            continue

        mesmo_nome = (
            bool(nome)
            and contato["nome"].strip().lower() == nome.strip().lower()
        )

        mesmo_telefone = (
            bool(digitos_telefone)
            and apenas_digitos(contato.get("telefone", "")) == digitos_telefone
        )

        if mesmo_nome or mesmo_telefone:
            return contato

    return None


# ---------------------------------------------------------------
# 【LEITURA DOS CAMPOS】⇒ Verifica e recebe os dados do usuário.
# ---------------------------------------------------------------

# Lê o input do usuário, exigindo preenchimento quando obrigatório
# e oferecendo atalhos para manter ou apagar valores durante a edição.
def ler_texto(mensagem, obrigatorio=True, atual=None):
    while True:

        # 【REGRA】Se houver um valor atual, permite mantê-lo com Enter.
        if atual is not None:
            texto = input(f"{mensagem} [{atual}]: ").strip()

            if texto == "":
                return atual

            # 【REGRA】O sinal '-' apaga campos opcionais durante a edição.
            if texto == "-" and not obrigatorio:
                return ""

        else:
            texto = input(f"{mensagem}: ").strip()

        # 【REGRA】Campo obrigatório não pode ficar vazio.
        if texto != "" or not obrigatorio:
            return texto

        print("  Campo obrigatório. Tente novamente.")


# Lê o telefone repetindo até que o número seja válido.
def ler_telefone(atual=None):
    while True:
        telefone = ler_texto("Telefone com DDD", atual=atual)

        if telefone_valido(telefone):
            return telefone

        print(" ※ Telefone inválido. Use 10 ou 11 dígitos.")


# Lê o e-mail, permitindo deixar o campo vazio.
def ler_email(atual=None):
    while True:
        email = ler_texto(
            "E-mail (opcional)",
            obrigatorio=False,
            atual=atual
        )

        if email == "" or email_valido(email):
            return email

        print(" ※ E-mail inválido! Use o padrão: nome@dominio.com")


# Lê a data de nascimento, permitindo deixar o campo vazio.
def ler_data(atual=None):
    while True:
        data_texto = ler_texto(
            "Data de nascimento ⇒ DD/MM/AAAA ※ Opcional",
            obrigatorio=False,
            atual=atual
        )

        if data_texto == "":
            return ""

        # 【REGRA】Converte a data para o formato padrão DD/MM/AAAA.
        data_obj = parse_data(data_texto)

        if data_obj is not None:
            return data_obj.strftime("%d/%m/%Y")

        print(" ※ Data inválida! Use o formato: DD/MM/AAAA")


# ---------------------------------------------------------------
# 【FUNÇÃO PRINCIPAL】⇒ Realiza o cadastro de um novo contato.
# ---------------------------------------------------------------

def cadastrar_contato(contatos):
    """Cadastra um novo contato e o adiciona à lista principal."""

    print("\n=== NOVO CONTATO ===")
    print("(Campos marcados como 'opcional' podem ficar em branco: aperte Enter)\n")

    # 1. Nome (obrigatório) - verifica se já existe outro contato com esse nome.
    nome = ler_texto("Nome")

    if buscar_duplicado(contatos, nome=nome) is not None:
        print("Já existe um contato com esse nome. Cadastro cancelado.")
        return

    print("---------------------------------")

    # 2. Telefone (obrigatório) - valida o formato e verifica duplicidade.
    telefone = ler_telefone()

    existente = buscar_duplicado(contatos, telefone=telefone)

    if existente is not None:
        print(f"Esse telefone já está cadastrado para: {existente['nome']}.")
        print("Cadastro cancelado.")
        return

    print("---------------------------------")

    # 3. Campos opcionais - recebem os dados adicionais do contato.
    email = ler_email()
    endereco = ler_texto("Endereço (Opcional)", obrigatorio=False)
    apelido = ler_texto("Apelido (Opcional)", obrigatorio=False)
    nascimento = ler_data()
    observacoes = ler_texto("Observações (Opcional)", obrigatorio=False)

    print("---------------------------------")

    # 4. Organizar os dados recebidos em um dicionário.
    contato = {
        "nome": nome,
        "telefone": telefone,
        "email": email,
        "endereco": endereco,
        "apelido": apelido,
        "nascimento": nascimento,
        "observacoes": observacoes,
    }

    # 5. Adicionar o contato à lista principal e salvar no arquivo TXT.
    contatos.append(contato)
    salvar_contatos(contatos)

    print("Contato cadastrado com sucesso!")
