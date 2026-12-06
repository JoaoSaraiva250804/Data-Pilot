
import os
from dotenv import load_dotenv
from openai import OpenAI

# Carrega as variáveis do arquivo .env
load_dotenv()

# Recupera a chave da API
api_key = os.getenv("OPENROUTER_API_KEY")

if not api_key:
    raise ValueError("API Key não encontrada no arquivo .env")

# Configura o cliente da OpenRouter
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key
)

# Envia uma mensagem de teste
resposta = client.chat.completions.create(
    model="openrouter/free",
    messages=[
        {
            "role": "user",
            "content": "Olá! Responda em português e diga que a conexão funcionou."
        }
    ]
)

print(resposta.choices[0].message.content)
