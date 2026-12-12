from models import Conta, Categoria, engine, Status, Historico, Tipos, Revisao
from sqlmodel import Session, select
import customtkinter as ctk
import matplotlib
matplotlib.use("TkAgg") # Garante o backend correto antes de processar
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# --- FUNÇÃO PARA CRIAÇÃO DE GRÁFICO ---
def criar_grafico_por_conta():
    with Session(engine) as session:
        statement = select(Conta).where(
            Conta.status == Status.ATIVO, Conta.valor > 0
        )
        contas = session.exec(statement).all()

        if not contas:
            return False

        bancos = [i.banco for i in contas]
        total = [i.valor for i in contas]

        # 1. Limpa gráficos anteriores da memória para evitar travamentos
        plt.close("all")

        # 2. Define o estilo e cria a Figura explicitamente (SEM usar plt.figure puro)
        plt.style.use("ggplot")
        fig, ax = plt.subplots(figsize=(8, 5))

        # 3. Desenha o gráfico usando o objeto 'ax' criado
        ax.bar(bancos, total, color="teal")
        ax.set_title("Saldos Atuais por Banco (Contas com Saldo)")
        ax.set_ylabel("Valor (R$)")
        ax.tick_params(axis="x", rotation=45)
        fig.tight_layout()

        # --- NOVA ABORDAGEM: JANELA INTEGRADA NO CUSTOMTKINTER ---
        # Criamos uma janela filha controlada pelo CustomTkinter (Substitui o plt.show)
        janela_grafico = ctk.CTkToplevel()
        janela_grafico.title("Gráfico de Saldos")
        janela_grafico.geometry("850x550")

        # Garante que a janela fique visível por cima da principal
        janela_grafico.attributes("-topmost", True)

        # 4. ACOPLAMENTO DO MATPLOTLIB NO TKINTER
        # Criamos o Canvas vinculando a figura à nossa nova janela do CustomTkinter
        canvas = FigureCanvasTkAgg(fig, master=janela_grafico)
        canvas_widget = canvas.get_tk_widget()

        # Adiciona o widget na janela com margens
        canvas_widget.pack(fill="both", expand=True, padx=20, pady=20)

        # Renderiza o gráfico na tela
        canvas.draw()

        return True