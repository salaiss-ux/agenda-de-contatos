
# ---------------------------------------------------------------
# 【IMPORTAÇÕES】⇒ Funções utilizadas para integrar os módulos.
# ---------------------------------------------------------------

from .arquivos import carregar_contatos
from .cadastro import cadastrar_contato
from .busca import buscar_contato, listar_contatos
from .gerenciamento import editar_contato, excluir_contato


# ---------------------------------------------------------------
# 【MENU】⇒ Exibe as opções disponíveis na agenda de contatos.
# ---------------------------------------------------------------

def mostrar_menu():
    """Exibe as opções disponíveis na agenda de contatos."""

    print("\n========== AGENDA DE CONTATOS ==========")
    print("1 - Cadastrar contato")
    print("2 - Buscar contato")
    print("3 - Listar contatos")
    print("4 - Editar contato")
    print("5 - Excluir contato")
    print("0 - Sair")
    print("========================================")


# ---------------------------------------------------------------
# 【FUNÇÃO PRINCIPAL】⇒ Controla a execução do programa.
# ---------------------------------------------------------------

def main():
    """Carrega os contatos e controla a execução do programa."""

    # 1. Carregar os contatos salvos no arquivo TXT.
    contatos = carregar_contatos()

    print("\nBem-vindo à Agenda de Contatos!")
    print(f"Contatos carregados: {len(contatos)}")

    # 2. Repetir o menu até o usuário escolher sair.
    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()

        # 3. Executar a função correspondente à opção escolhida.
        if opcao == "1":
            cadastrar_contato(contatos)

        elif opcao == "2":
            buscar_contato(contatos)

        elif opcao == "3":
            listar_contatos(contatos)

        elif opcao == "4":
            editar_contato(contatos)

        elif opcao == "5":
            excluir_contato(contatos)

        # 4. Encerrar o programa.
        elif opcao == "0":
            print("\nPrograma encerrado. Até mais!")
            break

        # 5. Informar quando a opção digitada não existe.
        else:
            print("\nOpção inválida! Escolha uma opção do menu.")


# ---------------------------------------------------------------
# 【EXECUÇÃO】⇒ Inicia o programa quando este módulo é executado.
# ---------------------------------------------------------------

if __name__ == "__main__":
    main()
