import os
import sqlite3
import tempfile
import unittest

from agent.app import fazer_login, hash_senha


class AutenticacaoTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.original_cwd = os.getcwd()
        os.chdir(self.temp_dir.name)
        with sqlite3.connect("banco_de_dados.db") as conexao:
            conexao.execute(
                "CREATE TABLE usuarios (username TEXT PRIMARY KEY, password TEXT NOT NULL)"
            )

    def tearDown(self):
        os.chdir(self.original_cwd)
        self.temp_dir.cleanup()

    def test_hash_senha_usa_argon2id(self):
        senha = "uma-senha-de-teste"

        hash_armazenado = hash_senha(senha)

        self.assertTrue(hash_armazenado.startswith("$argon2id$"))
        self.assertNotEqual(hash_armazenado, senha)

    def test_login_aceita_senha_correta_com_hash_argon2id(self):
        with sqlite3.connect("banco_de_dados.db") as conexao:
            conexao.execute(
                "INSERT INTO usuarios (username, password) VALUES (?, ?)",
                ("ana", hash_senha("senha-correta")),
            )

        self.assertEqual(fazer_login("ana", "senha-correta"), "Acesso Permitido")

    def test_login_rejeita_senha_incorreta(self):
        with sqlite3.connect("banco_de_dados.db") as conexao:
            conexao.execute(
                "INSERT INTO usuarios (username, password) VALUES (?, ?)",
                ("ana", hash_senha("senha-correta")),
            )

        self.assertEqual(fazer_login("ana", "senha-errada"), "Acesso Negado")

    def test_login_rejeita_senha_legada_em_texto_puro(self):
        with sqlite3.connect("banco_de_dados.db") as conexao:
            conexao.execute(
                "INSERT INTO usuarios (username, password) VALUES (?, ?)",
                ("ana", "senha-correta"),
            )

        self.assertEqual(fazer_login("ana", "senha-correta"), "Acesso Negado")

    def test_login_rejeita_entrada_com_tentativa_de_injecao_sql(self):
        self.assertEqual(
            fazer_login("' OR 1=1 --", "qualquer-coisa"),
            "Acesso Negado",
        )

    def test_login_rejeita_tipos_invalidos(self):
        self.assertEqual(fazer_login(None, "senha"), "Acesso Negado")
        self.assertEqual(fazer_login("ana", None), "Acesso Negado")


if __name__ == "__main__":
    unittest.main()
