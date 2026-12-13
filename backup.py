import os
import sys
import sqlite3
import dropbox
from dropbox.files import WriteMode
from dotenv import load_dotenv
from pathlib import Path

# --- CONFIGURAÇÃO DOS DIRETÓRIOS ---
if getattr(sys, 'frozen', False):
    diretorio_atual = Path(sys.executable).parent
else:
    diretorio_atual = Path(__file__).parent

# --- CONFIGURAÇÃO DO ARQUIVO .ENV ---
project_dir = Path(__file__).resolve().parent
load_dotenv(dotenv_path=project_dir / ".env")
load_dotenv(dotenv_path=project_dir / "src" / ".env", override=False)

# --- CONFIGURAÇÃO DO DROPBOX ---
APP_KEY = os.getenv("APP_KEY")
APP_SECRET = os.getenv("APP_SECRET")
REFRESH_TOKEN = os.getenv("REFRESH_TOKEN")

# --- ARQUIVOS ---
ARQUIVO_LOCAL = diretorio_atual / "database.db"
ARQUIVO_TEMP = diretorio_atual / "database_nuvem_temp.db"
ARQUIVO_DROPBOX = "/database.db"

# --- CONFIGURAÇÃO DO HISTÓRICO ---
TABELA_HISTORICO = "historico"
COLUNA_ID = "id"

# --- CONEXÃO COM DROPBOX ---
def conectar():
    return dropbox.Dropbox(
        app_key=APP_KEY,
        app_secret=APP_SECRET,
        oauth2_refresh_token=REFRESH_TOKEN
    )

# --- ATUALIZA A VERSÃO DO BANCO ---
def atualiza_versao(caminho_banco):
    # Atualiza a data/hora da última alteração no banco.
    try:
        conn = sqlite3.connect(caminho_banco)
        cursor = conn.cursor()

        cursor.execute("""
            UPDATE revisao
            SET versao = datetime('now', 'localtime')
            WHERE id = 1
        """)

        conn.commit()
        conn.close()

        return True

    except Exception as e:

        print(f"\nErro ao atualizar versão do banco: {e}")

        return False

# --- OBTÉM A VERSÃO DO BANCO ---
def obter_versao_sqlite(caminho_banco):
    # Retorna a data/hora da última alteração do banco.
    if not os.path.exists(caminho_banco):
        return None

    try:
        conn = sqlite3.connect(caminho_banco)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT versao
            FROM revisao
            WHERE id = 1
        """)

        resultado = cursor.fetchone()

        conn.close()

        if resultado:
            return resultado[0]

        return None

    except Exception as e:

        print(f"\nErro ao ler versão do banco {caminho_banco}: {e}")

        return None

# --- OBTÉM O ÚLTIMO ID DO HISTÓRICO ---
def obter_ultimo_id_sqlite(caminho_banco):

    if not os.path.exists(caminho_banco):
        return 0

    try:
        conn = sqlite3.connect(caminho_banco)
        cursor = conn.cursor()

        cursor.execute(
            f"SELECT MAX({COLUNA_ID}) "
            f"FROM {TABELA_HISTORICO}"
        )

        resultado = cursor.fetchone()[0]

        conn.close()

        return resultado if resultado is not None else 0

    except Exception as e:

        print(f"\nErro ao ler o banco {caminho_banco}: {e}")

        return 0

# --- VERIFICA E ATUALIZA O BANCO LOCAL ---
def verificar_e_atualizar_local():

    try:
        dbx = conectar()

        # 1. REMOVE TEMPORÁRIO ANTERIOR
        if os.path.exists(ARQUIVO_TEMP):
            os.remove(ARQUIVO_TEMP)

        # 2. BAIXA BANCO DO DROPBOX
        print("\nBaixando banco da nuvem para verificação...")
        dbx.files_download_to_file(
            str(ARQUIVO_TEMP),
            ARQUIVO_DROPBOX
        )

        # 3. OBTÉM AS VERSÕES
        versao_local = obter_versao_sqlite(
            ARQUIVO_LOCAL
        )

        versao_nuvem = obter_versao_sqlite(
            ARQUIVO_TEMP
        )

        print()
        print("==========================================")
        print("VERIFICAÇÃO DO BANCO")
        print("==========================================")
        print(f"Versão local : {versao_local}")
        print(f"Versão nuvem : {versao_nuvem}")
        print("==========================================")
        print()

        # 4. BANCO LOCAL NÃO EXISTE OU NÃO POSSUI VERSÃO
        if versao_local is None:

            print("\nBanco local não possui versão.")
            print("Usando o banco da nuvem.")

            # SUBSTITUI O BANCO LOCAL PELO BANCO DA NUVEM
            if os.path.exists(ARQUIVO_LOCAL):
                os.remove(ARQUIVO_LOCAL)

            os.rename(
                ARQUIVO_TEMP,
                ARQUIVO_LOCAL
            )

            print("\nBanco da nuvem copiado para o computador.")
            print("Banco local atualizado com sucesso.")

            return True

        # 5. BANCO DA NUVEM NÃO POSSUI VERSÃO
        if versao_nuvem is None:

            print("\nBanco da nuvem não possui versão.")
            print("Mantendo banco local.")

            if os.path.exists(ARQUIVO_TEMP):
                os.remove(ARQUIVO_TEMP)

            return False

        # 6. COMPARA AS VERSÕES
        if versao_nuvem > versao_local:

            print("\nBanco da nuvem é MAIS RECENTE.")
            print("Atualizando banco local...")

            # REMOVE BANCO LOCAL
            if os.path.exists(ARQUIVO_LOCAL):
                os.remove(ARQUIVO_LOCAL)

            # RENOMEIA O TEMPORÁRIO
            os.rename(
                ARQUIVO_TEMP,
                ARQUIVO_LOCAL
            )

            print("\nBanco local atualizado com sucesso.")

            return True

        # 7. LOCAL É IGUAL OU MAIS RECENTE
        if versao_local == versao_nuvem:
            print("\nOs bancos possuem a mesma versão.")

        else:
            print("\nBanco local é MAIS RECENTE.")

        print("\nBanco local será mantido.")

        # 8. REMOVE TEMPORÁRIO
        if os.path.exists(ARQUIVO_TEMP):
            os.remove(ARQUIVO_TEMP)

        return False

    except Exception as ex:

        print()
        print("ERRO durante a verificação/sincronização:")
        print(ex)
        print()

        if os.path.exists(ARQUIVO_TEMP):
            os.remove(ARQUIVO_TEMP)

        return False

# --- ENVIA BACKUP PARA O DROPBOX ---
def enviar_backup():
    try:
        if not os.path.exists(ARQUIVO_LOCAL):
            print(
                "\nBanco local não encontrado "
                "para envio."
            )

            return False

        dbx = conectar()

        print("\nEnviando banco local para o Dropbox...")

        with open(ARQUIVO_LOCAL, "rb") as arquivo:

            dbx.files_upload(
                arquivo.read(),
                ARQUIVO_DROPBOX,
                mode=WriteMode.overwrite
            )

        print("\nBackup enviado com sucesso.")

        return True

    except Exception as ex:
        print(
            f"\nErro ao enviar backup: {ex}"
        )

        return False

# --- EXECUÇÃO PRINCIPAL ---
if __name__ == "__main__":

    print()
    print("==========================================")
    print("        SINCRONIZAÇÃO DO BANCO")
    print("==========================================")
    print()

    # Primeiro verifica se a nuvem possui
    # uma versão mais recente
    verificar_e_atualizar_local()

    # Depois faz o backup normalmente
    enviar_backup()

    print()
    print("Processo finalizado.")
    print()
