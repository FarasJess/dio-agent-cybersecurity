import sqlite3

def entrar(usuario, senha):
    conexao = sqlite3.connect("usuarios.db")
    cursor = conexao.cursor()
    # Corrigido: consulta parametrizada; o driver trata os valores como dados, nunca como SQL
    cursor.execute(
        "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?",
        (usuario, senha),
    )
    return cursor.fetchone()
