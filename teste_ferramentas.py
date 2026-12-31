
from src.limpeza import carregar_e_limpar_dados
from src.assistente import responder_pergunta


# Carregar os dados de vendas
df = carregar_e_limpar_dados()

print("\n========== TESTE DO DATA PILOT IA ==========")

# Pergunta para a inteligência artificial
pergunta = "Qual categoria teve a maior receita? Mostre os valores."

print(f"\nPergunta: {pergunta}")
print("\nConsultando a inteligência artificial...")

try:
    resposta = responder_pergunta(pergunta, df)

    print("\nResposta do Data Pilot:")
    print(resposta)

except Exception as erro:
    print("\nErro durante o teste:")
    print(f"{type(erro).__name__}: {erro}")

print("\n============================================")