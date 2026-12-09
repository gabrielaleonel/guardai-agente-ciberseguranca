"""
Laboratório Educacional GuardAI — Exemplo CORRIGIDO e SEGURO
Demonstra a mitigação de SQL Injection com consultas parametrizadas (Prepared Statements)
e boas práticas adicionais de defesa em profundidade (hash de senha com PBKDF2).
"""

import hashlib
import hmac
import os
import sqlite3


def gerar_hash_senha(senha: str, salt: bytes | None = None) -> tuple[str, str]:
    """Gera hash seguro PBKDF2-HMAC-SHA256 usando apenas biblioteca padrão do Python."""
    if salt is None:
        salt = os.urandom(16)
    hash_bytes = hashlib.pbkdf2_hmac("sha256", senha.encode("utf-8"), salt, 200_000)
    return salt.hex(), hash_bytes.hex()


def criar_banco_seguro() -> sqlite3.Connection:
    """Cria um banco SQLite em memória armazenando apenas salt e hash da senha."""
    conexao = sqlite3.connect(":memory:")
    cursor = conexao.cursor()
    cursor.execute(
        """
        CREATE TABLE usuarios (
            id INTEGER PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            password_salt TEXT NOT NULL,
            password_hash TEXT NOT NULL
        )
        """
    )

    salt_hex, hash_hex = gerar_hash_senha("SenhaForte123!")
    # ✅ SEGURO: inserção parametrizada com marcadores (?)
    cursor.execute(
        "INSERT INTO usuarios (username, password_salt, password_hash) VALUES (?, ?, ?)",
        ("admin", salt_hex, hash_hex),
    )
    conexao.commit()
    return conexao


def login_seguro(conexao: sqlite3.Connection, usuario: str, senha: str) -> bool:
    """
    ✅ MITIGAÇÃO APLICADA:
    1. Consulta parametrizada (`?`): o banco trata a entrada estritamente como DADO,
       nunca como comando SQL executável (elimina o SQL Injection).
    2. Defesa em profundidade: comparação de hash com `hmac.compare_digest`
       (evita senhas em texto puro e ataques de tempo) e sem exibir queries em debug.
    """
    cursor = conexao.cursor()
    cursor.execute(
        "SELECT password_salt, password_hash FROM usuarios WHERE username = ?",
        (usuario,),
    )
    registro = cursor.fetchone()
    if registro is None:
        return False

    salt_hex, hash_esperado = registro
    _, hash_informado = gerar_hash_senha(senha, bytes.fromhex(salt_hex))
    return hmac.compare_digest(hash_informado, hash_esperado)


if __name__ == "__main__":
    db = criar_banco_seguro()

    print("=== Teste 1: Login legítimo ===")
    print("Acesso permitido?", login_seguro(db, "admin", "SenhaForte123!"))

    print("\n=== Teste 2: Validação contra tentativa de SQL Injection ===")
    entrada_maliciosa = "' OR '1'='1"
    print("Acesso bloqueado com sucesso?", not login_seguro(db, entrada_maliciosa, "qualquer"))
