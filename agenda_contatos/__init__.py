#  Para que serve o __init__.py?
# __init__.py é importante para a organização do nosso projeto.
# Ele indica ao Python que a pasta agenda_contatos pode ser tratada como um pacote Python.

# É isso que permite organizar os arquivos em uma pasta e fazer importações como:

# from .arquivos import carregar_contatos
# from .cadastro import cadastrar_contato
# from .busca import buscar_contato

# O ponto (.) significa que estamos importando algo de outro arquivo que está dentro do mesmo pacote.