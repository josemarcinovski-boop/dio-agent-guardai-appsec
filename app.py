import sqlite3
from contextlib import closing

def fazer_login(usuario, senha, caminho_banco="usuarios.db"):
    with closing(sqlite3.connect(caminho_banco)) as conexao:
        resultado = conexao.execute(
            "SELECT 1 FROM usuarios WHERE usuario = ? AND senha = ? LIMIT 1",
            (usuario, senha),
        ).fetchone()
    return "Acesso Permitido" if resultado else "Acesso Negado"