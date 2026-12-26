import os
import platform
import subprocess
import sys
import threading
import customtkinter as ctk
import darkdetect
import matplotlib
matplotlib.use("TkAgg") # Deve ser definido antes de qualquer outra importação do matplotlib nos templates
from backup import verificar_e_atualizar_local
from models import SQLModel, engine
from templates import AppFinanceiro

# --- DEFINE O CAMINHO DOS ARQUIVOS ---
def obter_caminho_recurso(caminho_relativo):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, caminho_relativo)

# --- VERIFICA QUAL O TEMA DO SISTEMA OPERACIONAL ---
def is_system_dark():

    # 1. Tenta detecção padrão (Excelente para Windows)
    if darkdetect.isDark():
        return True

    # 2. Fallback específico para o KDE Plasma no Bazzite (Linux)
    if platform.system() == "Linux":
        try:
            # Testa comandos para Plasma 6 e Plasma 5 de forma segura
            for cmd in ["kreadconfig6", "kreadconfig5"]:
                result = subprocess.run(
                    [cmd, "--group", "General", "--key", "ColorScheme"],
                    capture_output=True,
                    text=True,
                )
                theme_name = result.stdout.strip().lower()
                if "dark" in theme_name or "black" in theme_name:
                    return True
        except Exception:
            pass

    return False  # Claro por padrão caso falhe

# --- CLASSE PARA CARREGAMENTO DA TELA DE DONWLOAD ---
class TelaCarregamento(ctk.CTk):

    def __init__(self):
        super().__init__()

        # Configurações básicas da janela de carregamento
        self.title("Sincronizando Sistema")
        self.geometry("400x200")
        self.resizable(False, False)

        # Centraliza a janela na tela
        self.eval("tk::PlaceWindow . center")

        # Elementos visuais
        self.label_titulo = ctk.CTkLabel(
            self, text="Inicializando o Sistema", font=("Arial", 16, "bold")
        )
        self.label_titulo.pack(pady=(30, 10))

        self.label_status = ctk.CTkLabel(
            self, text="Conectando ao banco de dados...", font=("Arial", 12)
        )
        self.label_status.pack(pady=10)

        # Barra de progresso infinita (indica que algo está processando)
        self.progresso = ctk.CTkProgressBar(self, width=300)
        self.progresso.pack(pady=10)
        self.progresso.configure(mode="indeterminate")
        self.progresso.start()

        # Inicia o processo de carregamento em segundo plano (Thread)
        threading.Thread(target=self.executar_tarefas, daemon=True).start()

    def atualizar_status(self, texto):
        """Atualiza o texto que o operador visualiza de forma segura."""
        self.after(
            0,
            self.label_status.configure(text=texto)
        )

    def executar_tarefas(self):
        # Passo 1: Sincronização
        self.atualizar_status("\nSincronizando com o Dropbox (Verificando IDs)...")
        verificar_e_atualizar_local()

        # Passo 2: Integridade do Banco
        self.atualizar_status("\nVerificando integridade das tabelas...")
        SQLModel.metadata.create_all(engine)

        # Passo 3: Finalização
        self.atualizar_status("\nPronto! Abrindo interface...")

        # Fecha a janela de carregamento e chama a tela principal na thread principal do Tkinter
        self.after(500, self.finalizar_e_abrir_app)

    def finalizar_e_abrir_app(self):
        self.progresso.stop()
        self.withdraw()

        # Inicializa e abre a interface gráfica principal do seu sistema
        app = AppFinanceiro()
        app.loading_window = self
        app.mainloop()
        
# --- ABRIR A APLICAÇÃO ---
def iniciar_sistema():
    # Corrige problemas de renderização e fontes do CustomTkinter em binários compilados
    ctk.deactivate_automatic_dpi_awareness()

    # Aplica dinamicamente o tema antes de iniciar a primeira janela gráfica
    if is_system_dark():
        ctk.set_appearance_mode("dark")
    else:
        ctk.set_appearance_mode("light")

    ctk.set_default_color_theme("blue")

    # Inicia a tela de carregamento que gerenciará o fluxo
    app_loading = TelaCarregamento()
    app_loading.mainloop()

if __name__ == "__main__":
    iniciar_sistema()
