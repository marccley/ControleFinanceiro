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

# --- FUNÇÃO PARA ATUALIZAR UM REGISTRO NO HISTÓRICO ---
def atualizar_historico(id_historico: int, nova_descricao: str, novo_valor: float, nova_data: date, novo_banco_nome: str, nova_categoria_nome: str, novo_tipo_str: str):
    with Session(engine) as session:
        historico = session.get(Historico, id_historico)
        if not historico:
            raise ValueError("Registro de histórico não encontrado.")
        
        # 1. Busca as referências das novas entidades pelos nomes digitados
        nova_conta = session.exec(select(Conta).where(Conta.banco == novo_banco_nome)).first()
        nova_cat = session.exec(select(Categoria).where(Categoria.categoria == nova_categoria_nome)).first()
        
        if not nova_conta:
            raise ValueError(f"O banco '{novo_banco_nome}' não existe ou está incorreto.")
        if not nova_cat:
            raise ValueError(f"A categoria '{nova_categoria_nome}' não existe ou está incorreta.")
            
        if "ENTRADA" in novo_tipo_str.upper():
            novo_tipo = Tipos.ENTRADA
        else:
            novo_tipo = Tipos.SAIDA

        # 2. DESFAZ o efeito do saldo na conta antiga antes da edição
        conta_antiga = session.get(Conta, historico.conta_id)
        if conta_antiga:
            if historico.tipo == Tipos.ENTRADA:
                conta_antiga.valor -= historico.valor
            else:
                conta_antiga.valor += historico.valor

        # 3. APLICA o efeito do novo valor e tipo na conta nova (ou na mesma, se não mudou)
        if novo_tipo == Tipos.ENTRADA:
            nova_conta.valor += novo_valor
        else:
            nova_conta.valor -= novo_valor

        # 4. Atualiza os dados do histórico
        historico.descricao = nova_descricao
        historico.valor = novo_valor
        historico.data = nova_data
        historico.conta_id = nova_conta.id
        historico.categoria_id = nova_cat.id
        historico.tipo = novo_tipo
        
        session.commit()

# --- FUNÇÃO PARA ATUALIZAR A VERSÃO DO BANCO DE DADOS ---
def atualiza_versao():
    """ Atualiza a data/hora da última alteração no banco. """
    try:
        data_hora = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )
        with Session(engine) as session:
            revisao = session.exec(
                select(Revisao).where(Revisao.id == 1)
            ).first()
            if revisao:
                revisao.versao = data_hora
            else:
                revisao = Revisao(
                    id=1,
                    versao=data_hora
                )
                session.add(revisao)
            session.commit()
            print(f"\nAtualizado a tabela versão com a data: {data_hora}")
            return True

    except Exception as e:
        print(f"Erro ao atualizar versão do banco: {e}")
        return False

# --- FUNÇÃO PARA FILTRAR UM HISTÓRICO ---
def buscar_historicos_avancado(data_inicio: date, data_fim: date, banco_nome: str = "Todos"):
    with Session(engine) as session:
        statement = (
            select(Historico)
            .join(Conta)
            .where(Historico.data >= data_inicio, Historico.data <= data_fim)
            # --- Ordena da data mais antiga primeiro para a mais nova por último ---
            .order_by(Historico.data.asc())
            .options(joinedload(Historico.categoria), joinedload(Historico.conta))
        )
        if banco_nome != "Todos":
            statement = statement.where(Conta.banco == banco_nome)
            
        return session.exec(statement).all()

# --- FUNÇÃO PARA CALCULAR O SALDO NO PERÍODO ---
def calcular_saldo_periodo(data_inicio: date, data_fim: date, banco_nome: str = "Todos") -> Decimal:
    with Session(engine) as session:
        statement = (
            select(
                func.coalesce(
                    func.sum(
                        case(
                            (Historico.tipo == Tipos.ENTRADA, Historico.valor),
                            else_=-Historico.valor
                        )
                    ),
                    0
                )
            )
            .join(Conta)
            .where(
                # Historico.data >= data_inicio,
                Historico.data <= data_fim
            )
        )
        if banco_nome != "Todos":
            statement = statement.where(
                Conta.banco == banco_nome
            )
        resultado = session.exec(statement).one()
        formatado = "{:,.2f}".format(resultado).translate(str.maketrans(',.','.,'))
        print(f"\nSaldo Total do período é de: R$ {formatado}")
        return Decimal(str(resultado))

