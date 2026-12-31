
import pandas as pd


def carregar_e_limpar_dados():
    # Caminho da base original
    df = pd.read_csv("data/sales.csv")

    # Padronizar os status
    df["status"] = df["status"].str.strip().str.lower()

    # Converter a coluna de data
    df["data"] = pd.to_datetime(df["data"], errors="coerce")

    # Remover pedidos duplicados
    df = df.drop_duplicates(subset="pedido_id")

    # Criar a coluna de receita
    df["receita"] = df["quantidade"] * df["preco_unitario"]

    # Criar a pasta de destino, caso não exista
    import os
    os.makedirs("data_processed", exist_ok=True)

    # Salvar a base tratada
    df.to_csv(
        "data_processed/sales_clean.csv",
        index=False,
        sep=";",
        decimal=","
    )

    return df
