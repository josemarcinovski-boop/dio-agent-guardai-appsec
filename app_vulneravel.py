# VERSÃO VULNERÁVEL: usar SOMENTE no laboratório do próprio estudante.
# Serve de "antes" para comparar com o app.py corrigido (consulta parametrizada).
import sqlite3


def fazer_login(usuario, senha, caminho_banco="usuarios.db"):
    conexao = sqlite3.connect(caminho_banco)
    # FALHA (CWE-89): a entrada do usuário é concatenada direto no SQL.
    consulta = f"SELECT 1 FROM usuarios WHERE usuario = '{usuario}' AND senha = '{senha}' LIMIT 1"
    resultado = conexao.execute(consulta).fetchone()
    conexao.close()
    return "Acesso Permitido" if resultado else "Acesso Negado"
