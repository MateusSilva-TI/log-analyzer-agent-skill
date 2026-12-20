import hashlib
import hmac
import os
import sqlite3

CAMINHO_BD_PADRAO = "banco_de_dados.db"
ITERACOES_PBKDF2 = 600_000
TAMANHO_SAL = 16
TAMANHO_HASH = 32


def hash_senha(senha):
    """Cria um hash PBKDF2-HMAC-SHA256 com salt aleatório."""
    sal = os.urandom(TAMANHO_SAL)
    derivado = hashlib.pbkdf2_hmac(
        "sha256",
        senha.encode("utf-8"),
        sal,
        ITERACOES_PBKDF2,
        dklen=TAMANHO_HASH,
    )
    return f"pbkdf2_sha256${ITERACOES_PBKDF2}${sal.hex()}${derivado.hex()}"


def verificar_senha(senha, hash_armazenado):
    """Compara a senha com o hash usando comparação de tempo constante."""
    try:
        algoritmo, iteracoes, sal_hex, hash_hex = hash_armazenado.split("$")
        if algoritmo != "pbkdf2_sha256":
            return False

        iteracoes = int(iteracoes)
        if not 100_000 <= iteracoes <= 1_000_000:
            return False

        sal = bytes.fromhex(sal_hex)
        hash_esperado = bytes.fromhex(hash_hex)
        derivado = hashlib.pbkdf2_hmac(
            "sha256",
            senha.encode("utf-8"),
            sal,
            iteracoes,
            dklen=len(hash_esperado),
        )
        return hmac.compare_digest(derivado, hash_esperado)
    except (AttributeError, ValueError, TypeError):
        return False


_HASH_FANTASMA = hash_senha("senha-inexistente")


def fazer_login(usuario, senha, caminho_bd=CAMINHO_BD_PADRAO):
    """Autentica um usuário sem montar a consulta SQL com texto livre."""
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."

    conexao = None
    try:
        conexao = sqlite3.connect(caminho_bd)
        cursor = conexao.cursor()
        cursor.execute(
            "SELECT password FROM usuarios WHERE username = ?",
            (usuario,),
        )
        linha = cursor.fetchone()
    except sqlite3.Error:
        return "Acesso Negado."
    finally:
        if conexao is not None:
            conexao.close()

    if linha is None:
        # Executa um hash descartável para reduzir a diferença de tempo
        # entre usuário inexistente e senha errada.
        verificar_senha(senha, _HASH_FANTASMA)
        return "Acesso Negado."

    if verificar_senha(senha, linha[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."


def migrar_senhas_texto_plano(caminho_bd=CAMINHO_BD_PADRAO):
    """Uma única vez: converte senhas em texto puro para hash PBKDF2.

    Use apenas em bancos onde todas as senhas ainda são texto puro, como
    no app original. Faça backup do banco antes de rodar.
    """
    conexao = sqlite3.connect(caminho_bd)
    try:
        cursor = conexao.cursor()
        cursor.execute("SELECT id, password FROM usuarios")
        linhas = cursor.fetchall()

        atualizacoes = []
        for id_usuario, senha_atual in linhas:
            if not isinstance(senha_atual, str):
                continue
            if senha_atual.startswith("pbkdf2_sha256$"):
                continue
            atualizacoes.append((hash_senha(senha_atual), id_usuario))

        cursor.executemany(
            "UPDATE usuarios SET password = ? WHERE id = ?",
            atualizacoes,
        )
        conexao.commit()
    finally:
        conexao.close()