# ============================================================
#  chaves.py — as chaves de acesso do ChatBot
#
#  Carrega as variáveis do arquivo .env (que nunca vai pro
#  GitHub) e entrega as duas chaves que o bot precisa:
#  a do Telegram e a da IA (OpenRouter).
# ============================================================

import os

from dotenv import load_dotenv

# Lê o arquivo .env da raiz do projeto e coloca os valores
# nas variáveis de ambiente, pra gente buscar logo abaixo.
load_dotenv()

# Token do bot no Telegram, criado com o @BotFather.
CHAVE_API_TELEGRAM = os.getenv("TOKEN_TELEGRAM")

# Chave da IA no OpenRouter (openrouter.ai → Keys).
CHAVE_API_OPENROUTER = os.getenv("OPENROUTER_TOKEN")


# Confere se as duas chaves existem antes de ligar o bot.
# Se faltar alguma, devolve o nome dela pra avisar no terminal
# em vez de o bot quebrar sem explicação.
def conferir_chaves():
    faltando = []

    if not CHAVE_API_TELEGRAM:
        faltando.append("TOKEN_TELEGRAM")

    if not CHAVE_API_OPENROUTER:
        faltando.append("OPENROUTER_TOKEN")

    return faltando
