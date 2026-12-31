from src.limpeza import carregar_e_limpar_dados
from src.ferramentas import (
    consultar_resumo_vendas,
    consultar_receita_categoria,
    consultar_receita_mensal,
    consultar_cancelamentos
)


def executar_testes():
    print("\n========== TESTES DAS FERRAMENTAS ==========")

    # Carregar os dados
    df = carregar_e_limpar_dados()

    # Teste 1: Resumo geral
    resumo = consultar_resumo_vendas(df)
    assert resumo["pedidos_concluidos"] == 295
    assert resumo["pedidos_cancelados"] == 205
    print("[OK] Resumo geral das vendas")

    # Teste 2: Receita por categoria
    categorias = consultar_receita_categoria(df)
    assert "Acessórios" in categorias
    assert categorias["Acessórios"] == 149505.11
    print("[OK] Receita por categoria")

    # Teste 3: Receita mensal
    mensal = consultar_receita_mensal(df)
    assert len(mensal) == 12
    assert "2025-12" in mensal
    print("[OK] Receita mensal")

    # Teste 4: Cancelamentos
    cancelamentos = consultar_cancelamentos(df)
    assert cancelamentos["total_pedidos"] == 500
    assert cancelamentos["taxa_cancelamento"] == 41.0
    print("[OK] Análise de cancelamentos")

    print("\nTodos os testes foram concluídos com sucesso!")


if __name__ == "__main__":
    executar_testes()