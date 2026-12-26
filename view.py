from sqlalchemy import func, case
from decimal import Decimal, ROUND_HALF_UP
from models import Conta, Categoria, engine, Status, Historico, Tipos, Revisao
from sqlmodel import Session, select
from datetime import date, datetime
from sqlalchemy.orm import joinedload
from calendar import monthrange

# FUNÇÃO PARA ATUALIZAR UMA CONTA ---
def atualizar_conta(id_conta: int, novo_banco: str, novo_valor: float, novo_status: str):
    with Session(engine) as session:
        conta = session.get(Conta, id_conta)
        if not conta:
            raise ValueError("Conta não encontrada.")
        conta.banco = novo_banco
        conta.valor = novo_valor
        conta.status = Status.ATIVO if novo_status.upper() == "ATIVO" else Status.INATIVO
        session.commit()

