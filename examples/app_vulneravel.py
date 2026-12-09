"""
Laboratório Educacional GuardAI — Exemplo INTENCIONALMENTE VULNERÁVEL
AVISO: Este arquivo existe apenas para estudo local de AppSec (SQL Injection).
NUNCA utilize concatenação de strings em consultas SQL em projetos reais!
"""

import sqlite3


def criar_banco_laboratorio() -> sqlite3.Connection:
    """Cria um banco SQLite em memória apenas para simulação local."""
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
    )
    cursor.execute(
        "INSERT INTO usuarios (username, password) VALUES ('admin', 'SenhaForte123!')"
    )
    conexao.commit()
    return conexao


def login_vulneravel(conexao: sqlite3.Connection, usuario: str, senha: str) -> bool:
    """
    FALHA CRÍTICA (SQL Injection - OWASP A03 / MITRE ATT&CK T1190):
    A consulta abaixo concatena diretamente o que a pessoa digitou (f-string)
    dentro do comando SQL, permitindo alterar a lógica da consulta.
    """
    cursor = conexao.cursor()

    # ❌ VULNERÁVEL: entrada do usuário misturada diretamente no texto do SQL
    query = f"SELECT id, username FROM usuarios WHERE username = '{usuario}' AND password = '{senha}'"
    print(f"[DEBUG LAB] Query executada: {query}")

    cursor.execute(query)
    resultado = cursor.fetchone()
    return resultado is not None


if __name__ == "__main__":
    db = criar_banco_laboratorio()

    print("=== Teste 1: Login legítimo ===")
    print("Acesso permitido?", login_vulneravel(db, "admin", "SenhaForte123!"))

    print("\n=== Teste 2: Demonstração educacional da falha de concatenação ===")
    # Ao passar "' OR '1'='1", a condição WHERE passa a ser sempre verdadeira
    entrada_teste = "' OR '1'='1"
    print("Acesso permitido sem saber a senha?", login_vulneravel(db, entrada_teste, "qualquer"))
