# Data Pilot — Dashboard de Vendas com Inteligência Artificial

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?logo=streamlit)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)
![Plotly](https://img.shields.io/badge/Plotly-Visualizations-3F4F75?logo=plotly)
![OpenRouter](https://img.shields.io/badge/IA-OpenRouter-purple)

## Sobre o projeto

O **Data Pilot** é uma aplicação de análise de vendas desenvolvida em Python, que combina visualização de dados, indicadores de desempenho e Inteligência Artificial.

O projeto permite acompanhar os resultados comerciais por meio de um dashboard interativo e consultar informações sobre as vendas utilizando um assistente de IA que aciona ferramentas de análise desenvolvidas em Python.

O objetivo é transformar dados brutos em informações úteis para apoiar a tomada de decisões.

## Funcionalidades

### Dashboard de vendas

![Dashboard Data Pilot](screenshots/dashboard.webp)

- Receita total das vendas concluídas.
- Quantidade de pedidos concluídos.
- Ticket médio.
- Clientes únicos.
- Receita média por cliente.
- Taxa de cancelamento.
- Filtros por categoria e período.

### Visualização de dados
- Receita mensal.
- Receita por categoria.
- Indicadores comerciais apresentados em cards.
- Gráficos interativos com Plotly.

### Assistente de Inteligência Artificial

![Assistente Data Pilot](screenshots/assistente-ia.webp)

- Chat em português.
- Integração com modelos de IA através da API OpenRouter.
- Function Calling para selecionar ferramentas de análise.
- Consultas sobre receita por categoria.
- Consultas sobre receita mensal.
- Resumo de vendas.
- Análise de cancelamentos.

**Importante:** os cálculos são realizados pelas funções Python. A IA utiliza os resultados dessas ferramentas para elaborar as respostas.

## Tecnologias utilizadas

| Tecnologia | Aplicação |
|---|---|
| Python | Linguagem principal |
| Pandas | Tratamento e análise de dados |
| Streamlit | Interface do dashboard |
| Plotly | Visualização de dados |
| OpenAI SDK | Comunicação com API compatível |
| OpenRouter | Integração com modelos de IA |
| Git e GitHub | Versionamento e publicação |

## Estrutura do projeto

```text
data-pilot-vendas/
│
├── data/
│   └── sales.csv
│
├── data_processed/
│   └── sales_clean.csv
│
├── screenshots/
│   ├── dashboard.webp
│   └── assistente-ia.webp
│
├── src/
│   ├── __init__.py
│   ├── assistente.py
│   ├── ferramentas.py
│   ├── graficos.py
│   ├── indicadores.py
│   └── limpeza.py
│
├── app.py
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
├── teste_ia.py
├── teste_ferramentas.py
└── README.md
```

## Como executar o projeto

### 1. Clonar o repositório

```bash
git clone https://github.com/Anderson656-dev/data-pilot-vendas.git
```

### 2. Entrar na pasta

```bash
cd data-pilot-vendas
```

### 3. Criar ambiente virtual

```bash
python -m venv .venv
```

### 4. Ativar o ambiente virtual

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Instalar dependências

```bash
pip install -r requirements.txt
```

### 6. Configurar a API

Crie um arquivo `.env` na raiz do projeto, utilizando o `.env.example` como referência.

Configure:

```env
OPENROUTER_API_KEY=sua_chave_aqui
OPENROUTER_MODEL=openrouter/free
```

A chave da API deve permanecer privada e nunca deve ser publicada no GitHub.

### 7. Executar a aplicação

```bash
streamlit run app.py
```

O Streamlit abrirá o dashboard no navegador.

## Base de dados

O projeto utiliza o arquivo `sales.csv`, disponibilizado pelo Expert da DIO.

A base contém informações de pedidos, produtos, categorias, clientes, cidades, canais de venda, quantidades, preços e status dos pedidos.

O tratamento dos dados é realizado pelo módulo `src/limpeza.py`, que prepara a base para as análises.

## Aprendizados e conhecimentos aplicados

Durante o desenvolvimento deste projeto, foram aplicados conhecimentos de:

- Manipulação e tratamento de dados com Pandas.
- Construção de indicadores de desempenho.
- Desenvolvimento de dashboards interativos.
- Criação de gráficos para análise de dados.
- Integração de aplicações Python com APIs de IA.
- Function Calling e uso de ferramentas.
- Organização de projetos em módulos.
- Versionamento de código com Git e GitHub.

## Autor

Desenvolvido como projeto de aprendizagem e portfólio na área de Dados, Python e Inteligência Artificial.

**GitHub:** [Anderson656-dev](https://github.com/Anderson656-dev)

---

⭐ Se este projeto foi útil ou interessante, considere deixar uma estrela no repositório!