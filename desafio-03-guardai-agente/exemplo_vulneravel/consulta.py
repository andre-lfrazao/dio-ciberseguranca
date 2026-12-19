import sqlite3

# Base fictícia só pra esse teste (em memória, some quando o script termina)
def preparar_banco():
    conexao = sqlite3.connect(":memory:")
    conexao.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT, senha TEXT)")
    conexao.execute("INSERT INTO usuarios VALUES (1, 'admin', 'senha123')")
    conexao.execute("INSERT INTO usuarios VALUES (2, 'operador', 'mudar123')")
    conexao.commit()
    return conexao


def buscar_usuario(conexao, nome_digitado: str):
    # VULNERAVEL: a entrada do formulario de login entra direto na consulta, sem tratamento
    consulta = "SELECT * FROM usuarios WHERE nome = '" + nome_digitado + "'"
    print(f"[consulta montada] {consulta}")
    cursor = conexao.execute(consulta)
    return cursor.fetchall()


if __name__ == "__main__":
    conexao = preparar_banco()

    print("--- Busca normal, digitando um nome valido ---")
    print(buscar_usuario(conexao, "admin"))

    print("\n--- Busca com SQL Injection no campo de nome ---")
    entrada_maliciosa = "' OR '1'='1"
    print(buscar_usuario(conexao, entrada_maliciosa))
