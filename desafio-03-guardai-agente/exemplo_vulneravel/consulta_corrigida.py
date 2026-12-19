import sqlite3


def preparar_banco():
    conexao = sqlite3.connect(":memory:")
    conexao.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT, senha TEXT)")
    conexao.execute("INSERT INTO usuarios VALUES (1, 'admin', 'senha123')")
    conexao.execute("INSERT INTO usuarios VALUES (2, 'operador', 'mudar123')")
    conexao.commit()
    return conexao


def buscar_usuario(conexao, nome_digitado: str):
    # CORRIGIDO: a entrada do usuario vira parametro da consulta, nunca texto concatenado
    consulta = "SELECT * FROM usuarios WHERE nome = ?"
    cursor = conexao.execute(consulta, (nome_digitado,))
    return cursor.fetchall()


if __name__ == "__main__":
    conexao = preparar_banco()

    print("--- Busca normal, digitando um nome valido ---")
    print(buscar_usuario(conexao, "admin"))

    print("\n--- Mesma tentativa de injection de antes, agora neutralizada ---")
    entrada_maliciosa = "' OR '1'='1"
    print(buscar_usuario(conexao, entrada_maliciosa))
