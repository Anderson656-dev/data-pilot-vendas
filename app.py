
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
    page_title="Data Pilot | Inteligência de Vendas",
    page_icon="📊",
    layout="wide"
)


# ==========================================
# ESTILO VISUAL
# ==========================================

st.markdown("""
<style>

/* Fundo principal */
.stApp {
    background-color: #f4f7fb;
}

/* Área principal */
.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

/* Cabeçalhos */
h1, h2, h3 {
    color: #17365d;
}

/* Barra lateral */
section[data-testid="stSidebar"] {
    background-color: #ffffff;
    border-right: 1px solid #e2e8f0;
}

section[data-testid="stSidebar"] h2 {
    color: #17365d;
}

/* Cards de indicadores */
div[data-testid="stMetric"] {
    background-color: #ffffff;
    border: 1px solid #e2e8f0;
    border-radius: 12px;
    padding: 20px 18px;
    box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
    min-height: 115px;
}

/* Nome do indicador */
div[data-testid="stMetricLabel"] {
    color: #64748b;
    font-size: 14px;
}

/* Valor do indicador */
div[data-testid="stMetricValue"] {
    color: #17365d;
    font-size: 26px;
    font-weight: 700;
}

/* Separadores */
hr {
    border-color: #e2e8f0;
    margin-top: 1.5rem;
    margin-bottom: 1.5rem;
}

/* Botões */
.stButton button {
    border-radius: 8px;
}

/* Campo de conversa */
[data-testid="stChatInput"] {
    border-radius: 12px;
}

/* Mensagens do chat */
[data-testid="stChatMessage"] {
    border-radius: 12px;
}

/* Rodapé */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# FUNÇÕES AUXILIARES
# ==========================================

def formatar_moeda(valor):
    """Formata valores no padrão monetário brasileiro."""
    valor_formatado = f"{valor:,.2f}"
    valor_formatado = (
        valor_formatado
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )
    return f"R$ {valor_formatado}"


# ==========================================
# CARREGAMENTO DOS DADOS
# ==========================================

@st.cache_data
def carregar_dados():
    return carregar_e_limpar_dados()


try:
    df = carregar_dados()
except Exception as erro:
    st.error(f"Não foi possível carregar os dados: {erro}")
    st.stop()



# ==========================================
# CABEÇALHO
# ==========================================

st.markdown(
    """
<div style="background: linear-gradient(110deg, #17365d, #2563a6); padding: 28px 32px; border-radius: 14px; margin-bottom: 25px;">
<h1 style="color: white; margin: 0; font-size: 32px;">📊 Data Pilot</h1>
<p style="color: #e0ecff; font-size: 17px; margin: 8px 0 0 0;">Inteligência de Vendas</p>
<p style="color: #cbdcf2; font-size: 13px; margin: 5px 0 0 0;">Painel de acompanhamento e análise comercial</p>
</div>
""",
    unsafe_allow_html=True
)


# ==========================================
# FILTROS
# ==========================================

st.sidebar.markdown("## 🔎 Filtros")
st.sidebar.caption("Personalize a análise das vendas")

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

st.sidebar.divider()

st.sidebar.caption(
    "Data Pilot | Painel de inteligência comercial"
)


# ==========================================
# APLICAR FILTROS
# ==========================================

df_filtrado = df.copy()

if categoria != "Todas":
    df_filtrado = df_filtrado[
        df_filtrado["categoria"] == categoria
    ]

if isinstance(periodo, (tuple, list)) and len(periodo) == 2:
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

st.markdown("## 📈 Visão geral das vendas")
st.caption("Principais indicadores do desempenho comercial")

col1, col2, col3 = st.columns(3)

col1.metric(
    "💰 Receita realizada",
    formatar_moeda(indicadores["receita_total"])
)

col2.metric(
    "📦 Pedidos concluídos",
    f"{indicadores['total_pedidos']:,}".replace(",", ".")
)

col3.metric(
    "🧾 Ticket médio",
    formatar_moeda(indicadores["ticket_medio"])
)

col4, col5, col6 = st.columns(3)

col4.metric(
    "👥 Clientes únicos",
    f"{indicadores['clientes_unicos']:,}".replace(",", ".")
)

col5.metric(
    "💳 Receita média por cliente",
    formatar_moeda(receita_media_cliente)
)

col6.metric(
    "⚠️ Taxa de cancelamento",
    f"{indicadores['taxa_cancelamento']:.2f}%".replace(".", ",")
)


# ==========================================
# GRÁFICOS
# ==========================================

st.divider()

st.markdown("## 📊 Desempenho comercial")
st.caption("Acompanhe a evolução e a distribuição das receitas")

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

st.markdown("## ⚠️ Análise de cancelamentos")
st.caption("Indicadores relacionados aos pedidos cancelados")

col7, col8 = st.columns(2)

col7.metric(
    "Pedidos cancelados",
    f"{indicadores['total_cancelados']:,}".replace(",", ".")
)

col8.metric(
    "Taxa de cancelamento",
    f"{indicadores['taxa_cancelamento']:.2f}%".replace(".", ",")
)


# ==========================================
# ASSISTENTE DE INTELIGÊNCIA ARTIFICIAL
# ==========================================

st.divider()

st.markdown("## 🤖 Assistente Data Pilot")
st.caption(
    "Faça perguntas sobre as vendas e obtenha respostas "
    "baseadas nos dados analisados."
)

with st.container(border=True):

    st.markdown("**💬 Converse com seus dados**")

    st.caption(
        "Exemplos: Qual categoria teve a maior receita? "
        "Quantos pedidos foram cancelados?"
    )

    if "historico_chat" not in st.session_state:
        st.session_state.historico_chat = []

    # Exibir histórico
    for mensagem in st.session_state.historico_chat:
        with st.chat_message(mensagem["role"]):
            st.markdown(mensagem["content"])

    # Campo de pergunta
    pergunta = st.chat_input(
        "Digite sua pergunta sobre as vendas..."
    )

    # Processar pergunta
    if pergunta:

        st.session_state.historico_chat.append({
            "role": "user",
            "content": pergunta
        })

        with st.chat_message("user"):
            st.markdown(pergunta)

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

                    st.error(
                        "Não consegui consultar os dados neste momento. "
                        "Verifique a conexão com o OpenRouter. "
                        f"Detalhes: {type(erro).__name__}: {erro}"
                    )


# ==========================================
# RODAPÉ
# ==========================================

st.divider()

st.markdown(
    """
    <div style="
        text-align: center;
        color: #64748b;
        font-size: 12px;
        padding: 10px;
    ">
        Data Pilot | Análise de dados e inteligência comercial
        <br>
        Desenvolvido com Python, Streamlit e Inteligência Artificial
    </div>
    """,
    unsafe_allow_html=True
)