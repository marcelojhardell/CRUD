import sqlite3

MEU_BANCO = "sistema.db"

def criar_banco() -> bool:
    try:
        with sqlite3.connect(MEU_BANCO) as sistema:
            cur = sistema.cursor()
            cur.execute("""CREATE TABLE IF NOT EXISTS Pessoas (
            cod INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            altura REAL NOT NULL
            );""")
            return True

    except sqlite3.Error as erro:
        print(f"Erro no banco: {erro}")
        return False

def cadastrando_em_massa():
    cadastro = [
        ("1","Larissa","1.64"),
        ("2","Gustavo","1.79"),
        ("3","Thalya","1.55"),
    ]
    try:
        with sqlite3.connect(MEU_BANCO) as sistema:
            cur = sistema.cursor()
            cur.executemany("INSERT INTO Pessoas (cod, nome, altura) VALUES(?,?,?)", cadastro)
    except sqlite3.Error as erro:
        print(f"Erro no banco: {erro}")
def cadastrar_pessoa() -> bool:
    print("\n ==== NOVO CADASTRO DE PESSOA ====")


    val_nome = input("Nome: ").strip()
    if not val_nome:
        print("[ERRO] O nome é um campo obrigatorio")
        return False

    val_altura = input("Altura: ").strip().replace(",",".")
    if not val_altura:
        print("[ERRO] A altura é um cmapo obrigatorio")
        return False

    try:
        altura = float(val_altura)
        if altura <= 1.20 or altura >= 3.0:
            print("[ERRO] Valor incoerente para altura")
            return False
    except ValueError:
        print("[ERRO] a altura precisa ser um número")
        return False

    try:
        with sqlite3.connect(MEU_BANCO) as sistema:
            cur = sistema.cursor()
            cur.execute("INSERT INTO Pessoas (nome, altura) VALUES(?,?)", (val_nome, val_altura))
            print(f"O cadastro de {val_nome} foi realizado com sucesso!")
            return True

    except sqlite3.Error as erro:
        print(f"Erro no banco: {erro}")
        return False

def listar_pessoa() -> bool:
    try:
        with sqlite3.connect(MEU_BANCO) as sistema:
            cur = sistema.cursor()
            cur.execute("SELECT * FROM Pessoas ORDER BY nome;")
            primeiro = cur.fetchone()
            if not primeiro:
                print(f"[AVISO] Nenhuma pessoa foi cadastrada até agora.")
                return True

            print(f"\n" + "=" * 45)
            print(f"{'COD':<6} {'NOME':<28} {'ALTURA':>8}")
            print(f"-" * 45)

            vcod, vnome, valtura = primeiro
            print(f"{vcod:<6} {vnome:<28} {valtura:>8}m")
            for vcod, vnome, valtura in cur:
                print(f"{vcod:<6} {vnome:<28} {valtura:>8}m")
            return True

    except sqlite3.Error as erro:
        print(f"Erro no banco: {erro} ")
        return False
def atualizar_pessoa() -> bool:
    print("\n ==== ATUALIZAÇÃO CADASTRO ====")

    altura = input("Digite a nova altura: ").strip().replace(",",".")
    if not altura:
        print("[ERRO] o campo altura é obrigatorio")
        return False

    try:
        high = float(altura)
        if high <= 1.20 or high >= 3.0:
            print("[ERRO] altura incoerente")
            return False
    except ValueError:
        print("A altura precisa ser um numero")
        return False


    Identificador = input("Digite o ID do cadastro que vc quer alterar: ").strip()

    if not Identificador:
        print("[ERRO] o campo Id é obrigatorio")
        return False

    Id = int(Identificador)

    try:
        with sqlite3.connect(MEU_BANCO) as sistema:
            cur = sistema.cursor()
            cur.execute("SELECT nome, altura FROM Pessoas WHERE cod = ?;", (Id,))

            primeiro = cur.fetchone()

            if not primeiro:
                print(f"[ERRO] Pessoa com {Id} não encontrada")
                return False 

            vnome, valtura = primeiro

            print(f"Encontrei uma pessoa com esse Id {vnome} e {valtura}")
            conf = input("Deseja alterar o cadastro mesmo ? [S/N]")

            if conf != "S":
                print("A alteração do registro foi cancelada")
                return True
            else:
                cur.execute("UPDATE Pessoas SET altura = ? WHERE cod = ?;", (altura, Id))
                print(f"Registo {Id} alterado com sucesso!")
                return True
    except sqlite3.Error as erro:
        print(f"Erro no banco: {erro}")
        return False


def excluir_pessoa() -> bool:
    print("\n ==== EXCLUIR PESSOA ====")
    listar_pessoa()


    id = input("Digite o ID do cadastro : ").strip()
    if not id.isdigit():
        print("[ERRO] O cod é invalido")
        return False

    vcod = int(id)

    try:
        with sqlite3.connect(MEU_BANCO) as sistema:
            cur = sistema.cursor()
            cur.execute("SELECT nome, altura FROM Pessoas WHERE cod = ?;", (vcod,))
            pessoa = cur.fetchone()

            if not pessoa:
                print(f"[ERRO] Pessoa com código {vcod} não encontrada")
                return False

            vnome, valtura = pessoa

            print(f"\nEncontrei o registro {vnome} com {valtura:.2f}m de altura")
            conf = input("Tem certeza que deseja excluir ? [S/N]").strip().upper()

            if conf != "S":
                print(f"A exclusão foi do registro {vcod} {vnome} {valtura} foi cancelada.")
                return True

            cur.execute("DELETE FROM Pessoas WHERE cod = ?;", (vcod,))
            print(f"[Aviso] o registro com nome {vnome} foi excluido com sucesso!")
            return True
    except sqlite3.Error as erro:
        print(f"Erro no banco: {erro}")
        return False


def buscar_pessoa() -> bool:
    print("\n ==== BUSCAR REGISTRO ====")

    nome = str(input("Digite o nome do cadastro: "))
    if not nome:
        print("[ERRO] o campo nome é obrigatorio")
        return False

    try:
        with sqlite3.connect(MEU_BANCO) as sistema:
            sistema.row_factory = sqlite3.Row
            cur = sistema.cursor()
            cur.execute("SELECT * FROM Pessoas WHERE nome LIKE ?",(f"{nome}%",))
            total = 0
            for total, c in enumerate(cur, start=1):
                print(f"{c['cod']} || {c['nome']} || {c['altura']}")

            if total == 0:
                print(f"esse nome {nome} que vc digitou não existe")
                return False
            return True
    except sqlite3.Error as erro:
        print(f"Erro no banco: {erro}")
        return False
