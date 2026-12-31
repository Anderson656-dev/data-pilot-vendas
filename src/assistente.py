
import os
import json

from dotenv import load_dotenv
from openai import OpenAI

from src.ferramentas import (
    consultar_resumo_vendas,
    consultar_receita_categoria,
    consultar_receita_mensal,
    consultar_cancelamentos
)


# ==========================================
# 1. CARREGAR CONFIGURAÇÕES
# ==========================================

load_dotenv()

API_KEY = os.getenv("OPENROUTER_API_KEY")
MODEL = os.getenv("OPENROUTER_MODEL", "openrouter/free")


# ==========================================
# 2. VERIFICAR CHAVE DA API
# ==========================================

if not API_KEY:
    raise ValueError(
        "Chave OPENROUTER_API_KEY não encontrada no arquivo .env"
    )


# ==========================================
# 3. CONECTAR AO OPENROUTER
# ==========================================

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=API_KEY
)


# ==========================================
# 4. DEFINIR FERRAMENTAS DA IA
# ==========================================

FERRAMENTAS = [
    {
        "type": "function",
        "function": {
            "name": "consultar_resumo_vendas",
            "description": (
                "Consulta os indicadores gerais das vendas, "
                "incluindo receita, pedidos, ticket médio e clientes."
            ),
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "consultar_receita_categoria",
            "description": (
                "Consulta a receita total de cada categoria "
                "de produtos."
            ),
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "consultar_receita_mensal",
            "description": (
                "Consulta a receita das vendas concluídas "
                "em cada mês."
            ),
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "consultar_cancelamentos",
            "description": (
                "Consulta a quantidade de pedidos e cancelamentos, "
                "calculando a taxa de cancelamento sobre o DataFrame "
                "recebido. O DataFrame pode estar filtrado por "
                "categoria e período. Considere os dados recebidos "
                "como o universo da consulta."
            ),
            "parameters": {
                "type": "object",
                "properties": {},
                "required": []
            }
        }
    }
]


# ==========================================
# 5. RELACIONAR FERRAMENTAS ÀS FUNÇÕES PYTHON
# ==========================================

FUNCOES = {
    "consultar_resumo_vendas": consultar_resumo_vendas,
    "consultar_receita_categoria": consultar_receita_categoria,
    "consultar_receita_mensal": consultar_receita_mensal,
    "consultar_cancelamentos": consultar_cancelamentos
}


# ==========================================
# 6. TESTAR CONEXÃO COM A IA
# ==========================================

def testar_conexao():

    resposta = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "user",
                "content": (
                    "Olá! Responda em português: conexão realizada."
                )
            }
        ],
        max_tokens=100
    )

    return resposta.choices[0].message.content


# ==========================================
# 7. CONVERSAR COM O DATA PILOT
# ==========================================

def responder_pergunta(pergunta, df):

    mensagens = [
        {
            "role": "system",
            "content": """
Você é o assistente inteligente do Data Pilot,
um painel de análise de vendas.

REGRAS OBRIGATÓRIAS:

1. Responda sempre em português brasileiro.

2. Sempre que o usuário perguntar sobre números,
valores, quantidades, categorias, meses ou cancelamentos,
utilize a ferramenta Python correspondente.

3. Não diga que não possui ferramentas disponíveis
quando existir uma ferramenta adequada para a pergunta.

4. Utilize exclusivamente os resultados retornados
pelas ferramentas Python.

5. Não invente números, valores ou resultados.

6. Os dados recebidos podem estar filtrados por
categoria e período no dashboard.

7. Considere o DataFrame recebido como o universo
da consulta e respeite os filtros aplicados.

8. Se uma informação não puder ser obtida pelas
ferramentas disponíveis, explique essa limitação
sem inventar uma resposta.

9. Explique os resultados de maneira simples e objetiva.
"""
        },
        {
            "role": "user",
            "content": pergunta
        }
    ]

    # Primeira solicitação: IA analisa a pergunta
    resposta = client.chat.completions.create(
        model=MODEL,
        messages=mensagens,
        tools=FERRAMENTAS,
        tool_choice="auto",
        max_tokens=500
    )

    mensagem = resposta.choices[0].message

    # Guardar os resultados das ferramentas executadas
    resultados_consultados = []

    # Se a IA não solicitar ferramenta
    if not mensagem.tool_calls:

        if mensagem.content:
            return mensagem.content

        return (
            "A inteligência artificial não retornou uma resposta. "
            "Tente reformular sua pergunta."
        )

    # Adicionar solicitação de ferramenta ao histórico
    mensagens.append(
        mensagem.model_dump(exclude_none=True)
    )

    # Executar ferramentas solicitadas pela IA
    for chamada in mensagem.tool_calls:

        nome_funcao = chamada.function.name

        if nome_funcao not in FUNCOES:
            raise ValueError(
                f"Ferramenta não reconhecida: {nome_funcao}"
            )

        # Executar função Python com os dados recebidos
        resultado = FUNCOES[nome_funcao](df)

        # Guardar resultado para eventual resposta alternativa
        resultados_consultados.append({
            "ferramenta": nome_funcao,
            "resultado": resultado
        })

        # Enviar resultado para a IA
        mensagens.append({
            "role": "tool",
            "tool_call_id": chamada.id,
            "content": json.dumps(
                resultado,
                ensure_ascii=False
            )
        })

    # Segunda solicitação: IA explica os resultados
    resposta_final = client.chat.completions.create(
        model=MODEL,
        messages=mensagens,
        max_tokens=500
    )

    conteudo = resposta_final.choices[0].message.content

    # Se a IA gerar uma resposta textual
    if conteudo and conteudo.strip():
        return conteudo

    # Resposta alternativa caso a IA não gere texto
    return (
        "A consulta foi realizada com sucesso. "
        "Confira os resultados calculados pelo Python:\n\n"
        + json.dumps(
            resultados_consultados,
            ensure_ascii=False,
            indent=2
        )
    )