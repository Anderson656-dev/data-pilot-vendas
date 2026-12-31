
import pandas as pd
import plotly.express as px


def criar_grafico_receita_mensal(df):

    # Considerar somente pedidos concluídos
    vendas = df[df["status"] == "concluido"].copy()

    # Agrupar receita por mês
    vendas["mes"] = vendas["data"].dt.to_period("M").astype(str)

    receita_mensal = (
        vendas.groupby("mes", as_index=False)["receita"]
        .sum()
    )

    # Criar gráfico
    fig = px.bar(
        receita_mensal,
        x="mes",
        y="receita",
        title="Receita por mês",
        labels={
            "mes": "Mês",
            "receita": "Receita (R$)"
        },
        text_auto=".2s"
    )

    fig.update_layout(
        xaxis_title="Mês",
        yaxis_title="Receita (R$)",
        template="plotly_white"
    )

    return fig


def criar_grafico_receita_categoria(df):

    # Considerar somente pedidos concluídos
    vendas = df[df["status"] == "concluido"].copy()

    # Agrupar receita por categoria
    receita_categoria = (
        vendas.groupby("categoria", as_index=False)["receita"]
        .sum()
        .sort_values("receita", ascending=False)
    )

    # Criar gráfico
    fig = px.bar(
        receita_categoria,
        x="categoria",
        y="receita",
        title="Receita por categoria",
        labels={
            "categoria": "Categoria",
            "receita": "Receita (R$)"
        },
        text_auto=".2s"
    )

    fig.update_layout(
        xaxis_title="Categoria",
        yaxis_title="Receita (R$)",
        template="plotly_white"
    )

    return fig
