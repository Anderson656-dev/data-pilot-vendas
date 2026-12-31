
def calcular_indicadores(df):

    # Separar pedidos concluídos e cancelados
    vendas_concluidas = df[df["status"] == "concluido"]
    vendas_canceladas = df[df["status"] == "cancelado"]

    # Calcular receita
    receita_total = vendas_concluidas["receita"].sum()

    # Quantidade de pedidos concluídos
    total_pedidos = len(vendas_concluidas)

    # Ticket médio
    ticket_medio = (
        receita_total / total_pedidos
        if total_pedidos > 0 else 0
    )

    # Clientes únicos
    clientes_unicos = vendas_concluidas["cliente_id"].nunique()

    # Taxa de cancelamento
    total_cancelados = len(vendas_canceladas)
    total_registros = len(df)

    taxa_cancelamento = (
        total_cancelados / total_registros * 100
        if total_registros > 0 else 0
    )

    # Devolver todos os indicadores
    return {
        "receita_total": receita_total,
        "total_pedidos": total_pedidos,
        "ticket_medio": ticket_medio,
        "clientes_unicos": clientes_unicos,
        "total_cancelados": total_cancelados,
        "taxa_cancelamento": taxa_cancelamento
    }
