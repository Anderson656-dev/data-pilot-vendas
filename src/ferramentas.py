
import pandas as pd


def consultar_resumo_vendas(df):
    """
    Retorna os principais indicadores das vendas.
    """

    vendas = df[df["status"] == "concluido"]
    canceladas = df[df["status"] == "cancelado"]

    receita = vendas["receita"].sum()
    pedidos = len(vendas)
    clientes = vendas["cliente_id"].nunique()

    ticket_medio = receita / pedidos if pedidos else 0

    taxa_cancelamento = (
        len(canceladas) / len(df) * 100
        if len(df) else 0
    )

    return {
        "receita_total": round(float(receita), 2),
        "pedidos_concluidos": int(pedidos),
        "ticket_medio": round(float(ticket_medio), 2),
        "clientes_unicos": int(clientes),
        "pedidos_cancelados": int(len(canceladas)),
        "taxa_cancelamento": round(float(taxa_cancelamento), 2)
    }


def consultar_receita_categoria(df):
    """
    Retorna a receita realizada por categoria.
    """

    vendas = df[df["status"] == "concluido"]

    resultado = (
        vendas.groupby("categoria")["receita"]
        .sum()
        .sort_values(ascending=False)
    )

    return {
        categoria: round(float(valor), 2)
        for categoria, valor in resultado.items()
    }


def consultar_receita_mensal(df):
    """
    Retorna a receita realizada por mês.
    """

    vendas = df[df["status"] == "concluido"].copy()

    vendas["mes"] = vendas["data"].dt.strftime("%Y-%m")

    resultado = (
        vendas.groupby("mes")["receita"]
        .sum()
        .sort_index()
    )

    return {
        mes: round(float(valor), 2)
        for mes, valor in resultado.items()
    }


def consultar_cancelamentos(df):
    """
    Retorna informações sobre pedidos cancelados.
    """

    total = len(df)
    cancelados = len(df[df["status"] == "cancelado"])

    taxa = cancelados / total * 100 if total else 0

    return {
        "total_pedidos": int(total),
        "pedidos_cancelados": int(cancelados),
        "taxa_cancelamento": round(float(taxa), 2)
    }