import sqlite3
from contextlib import closing

from argon2 import PasswordHasher, Type
from argon2.exceptions import InvalidHashError, VerificationError


_password_hasher = PasswordHasher(type=Type.ID)


def hash_senha(senha):
    """Gera um hash Argon2id para armazenar, nunca a senha em texto puro."""
    if not isinstance(senha, str):
        raise TypeError("senha deve ser uma string")
    return _password_hasher.hash(senha)


def fazer_login(usuario, senha):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado"

    with closing(sqlite3.connect("banco_de_dados.db")) as conexao:
        resultado = conexao.execute(
            "SELECT password FROM usuarios WHERE username = ? LIMIT 1",
            (usuario,),
        ).fetchone()

    if resultado is None:
        return "Acesso Negado"

    try:
        senha_valida = _password_hasher.verify(resultado[0], senha)
    except (InvalidHashError, VerificationError, TypeError):
        return "Acesso Negado"

    return "Acesso Permitido" if senha_valida else "Acesso Negado"

