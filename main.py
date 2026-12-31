
from src.limpeza import carregar_e_limpar_dados
from src.indicadores import calcular_indicadores


def main():
    df = carregar_e_limpar_dados()

    indicadores = calcular_indicadores(df)

    print("\n========== INDICADORES DE VENDAS ==========")

    print(f"Receita total: R$ {indicadores['receita_total']:,.2f}")
    print(f"Pedidos concluídos: {indicadores['total_pedidos']}")
    print(f"Ticket médio: R$ {indicadores['ticket_medio']:,.2f}")
    print(f"Clientes únicos: {indicadores['clientes_unicos']}")
    print(f"Pedidos cancelados: {indicadores['total_cancelados']}")
    print(f"Taxa de cancelamento: {indicadores['taxa_cancelamento']:.2f}%")

    print("\n===========================================")


if __name__ == "__main__":
    main()
