
from src.assistente import testar_conexao


print("Conectando ao OpenRouter...")

try:
    resposta = testar_conexao()

    print("\nResposta da inteligência artificial:")
    print(resposta)

except Exception as erro:
    print("\nNão foi possível conectar.")
    print(f"Detalhes: {erro}")