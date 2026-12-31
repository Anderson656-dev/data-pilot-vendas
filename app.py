
import streamlit as st

from src.limpeza import carregar_e_limpar_dados
from src.indicadores import calcular_indicadores
from src.graficos import (
    criar_grafico_receita_mensal,
    criar_grafico_receita_categoria
)
from src.assistente import responder_pergunta


# ==========================================
# CONFIGURAÇÃO DA PÁGINA
# ==========================================

st.set_page_config(
    page_title="Data Pilot | Dashboard",
    page_icon="📊",
    layout="wide"
)


# ==========================================
# ESTILO VISUAL
# ==========================================

st.markdown("""
<style>
    .main {
        background-color: #f5f7fb;
    }

    h1 {
        color: #172554;
    }

    div[data-testid="stMetric"] {
        background-color: white;
        border: 1px solid #e5e7eb;
        padding: 18px;
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# CABEÇALHO
# ==========================================

st.title("📊 Data Pilot")
st.subheader("Inteligência de Vendas")
st.caption("Painel de acompanhamento e análise comercial")


# ==========================================
# CARREGAMENTO DOS DADOS
# ==========================================

@st.cache_data
def carregar_dados():
    return carregar_e_limpar_dados()


df = carregar_dados()


# ==========================================
# FILTROS
# ==========================================

st.sidebar.header("Filtros")

categorias = sorted(df["categoria"].dropna().unique())

categoria = st.sidebar.selectbox(
    "Categoria",
    ["Todas"] + categorias
)

data_minima = df["data"].min().date()
data_maxima = df["data"].max().date()

periodo = st.sidebar.date_input(
    "Período das vendas",
    value=(data_minima, data_maxima),
    min_value=data_minima,
    max_value=data_maxima
)


# ==========================================
# APLICAR FILTROS
# ==========================================

df_filtrado = df.copy()

if categoria != "Todas":
    df_filtrado = df_filtrado[
        df_filtrado["categoria"] == categoria
    ]

if isinstance(periodo, tuple) and len(periodo) == 2:
    inicio, fim = periodo

    df_filtrado = df_filtrado[
        (df_filtrado["data"].dt.date >= inicio) &
        (df_filtrado["data"].dt.date <= fim)
    ]


# ==========================================
# INDICADORES
# ==========================================

indicadores = calcular_indicadores(df_filtrado)

receita_media_cliente = (
    indicadores["receita_total"] /
    indicadores["clientes_unicos"]
    if indicadores["clientes_unicos"] > 0 else 0
)


# ==========================================
# VISÃO GERAL
# ==========================================

st.divider()
st.subheader("Visão geral das vendas")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Receita realizada",
    f"R$ {indicadores['receita_total']:,.2f}"
)

col2.metric(
    "Pedidos concluídos",
    indicadores["total_pedidos"]
)

col3.metric(
    "Ticket médio",
    f"R$ {indicadores['ticket_medio']:,.2f}"
)

col4, col5, col6 = st.columns(3)

col4.metric(
    "Clientes únicos",
    indicadores["clientes_unicos"]
)

col5.metric(
    "Receita média por cliente",
    f"R$ {receita_media_cliente:,.2f}"
)

col6.metric(
    "Taxa de cancelamento",
    f"{indicadores['taxa_cancelamento']:.2f}%"
)


# ==========================================
# GRÁFICOS
# ==========================================

st.divider()
st.subheader("Desempenho comercial")

grafico1, grafico2 = st.columns(2)

with grafico1:
    st.plotly_chart(
        criar_grafico_receita_mensal(df_filtrado),
        use_container_width=True
    )

with grafico2:
    st.plotly_chart(
        criar_grafico_receita_categoria(df_filtrado),
        use_container_width=True
    )


# ==========================================
# CANCELAMENTOS
# ==========================================

st.divider()
st.subheader("Análise de cancelamentos")

col7, col8 = st.columns(2)

col7.metric(
    "Pedidos cancelados",
    indicadores["total_cancelados"]
)

col8.metric(
    "Taxa de cancelamento",
    f"{indicadores['taxa_cancelamento']:.2f}%"
)


# ==========================================
# ASSISTENTE DE INTELIGÊNCIA ARTIFICIAL
# ==========================================

st.divider()

st.header("🤖 Converse com o Data Pilot")
st.write(
    "Faça perguntas sobre as vendas e receba respostas "
    "baseadas nos dados reais da loja."
)

# Criar histórico da conversa
if "historico_chat" not in st.session_state:
    st.session_state.historico_chat = []


# Exibir mensagens anteriores
for mensagem in st.session_state.historico_chat:

    with st.chat_message(mensagem["role"]):
        st.markdown(mensagem["content"])


# Campo de pergunta
pergunta = st.chat_input(
    "Ex.: Qual categoria teve a maior receita?"
)


# Processar pergunta
if pergunta:

    # Mostrar pergunta do usuário
    st.session_state.historico_chat.append({
        "role": "user",
        "content": pergunta
    })

    with st.chat_message("user"):
        st.markdown(pergunta)

    # Consultar inteligência artificial
    with st.chat_message("assistant"):

        with st.spinner("Analisando os dados de vendas..."):

            try:
                resposta = responder_pergunta(
                    pergunta,
                    df_filtrado
                )

                st.markdown(resposta)

                st.session_state.historico_chat.append({
                    "role": "assistant",
                    "content": resposta
                })

            except Exception as erro:

                mensagem_erro = (
                    "Não consegui consultar os dados neste momento. "
                    "Verifique a conexão com o OpenRouter. "
                    f"Detalhes: {type(erro).__name__}: {erro}"
                )

                st.error(mensagem_erro)


# ==========================================
# RODAPÉ
# ==========================================

st.divider()

st.caption(
    "Data Pilot | Análise de dados e inteligência comercial"
)