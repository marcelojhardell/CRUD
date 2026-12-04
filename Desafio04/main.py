from Bancodedados.Desafio04.CRUD import *


def exibir_menu():
    print("\n" + "=" * 30)
    print("     SISTEMA DE CADASTRO")
    print("=" * 30)
    print("1 - Cadastrar pessoas")
    print("2 - Listar pessoas")
    print("3 - Atualizar pessoas")
    print("4 - Excluir pessoas")
    print("5 - Busca por nome")
    print("0 - Sair")
    print("=" * 30)

def main():
    #cadastrando_em_massa()
    if not criar_banco():
        print("Algum problema aconteceu ao criar o banco ")
        raise SystemExit

    while True:

        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()
        match opcao:

            case "1":
                if not cadastrar_pessoa():
                    print("Não foi possivel cadastrar essa pessoa")

            case "2":
                if not listar_pessoa():
                    print("Não foi possivel listar essa pessoa")

            case "3":
                if not atualizar_pessoa():
                    print("Não foi possivel atualizar essa pessoa")

            case "4":
                if not excluir_pessoa():
                    print("Não foi possivel excluir essa pessoa")

            case "5":
                if not buscar_pessoa():
                    print("Não foi possivel buscar essa pessoa")

            case "0":
                print("Saindo do sistema...")
                break

            case _:
                print("[ERRO] digite um numero entre 0 a 5")

        input("Pressione ENTER para continuar...")

if __name__ == "__main__":
     main()