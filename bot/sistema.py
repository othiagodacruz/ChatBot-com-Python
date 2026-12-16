# ============================================================
#  sistema.py — a integração com a IA (OpenRouter)
#
#  Recebe a conversa (as últimas mensagens da pessoa), manda
#  pra IA pelo OpenRouter e devolve a resposta em texto.
#  Se a IA falhar ou demorar, devolve um aviso amigável em
#  vez de deixar o bot travado.
# ============================================================

import requests

from .chaves import CHAVE_API_OPENROUTER

# Endereço da API do OpenRouter, no formato de conversa.
URL_IA = "https://openrouter.ai/api/v1/chat/completions"

# Modelo gratuito usado pelo ChatBot. Pode ser trocado por
# qualquer outro modelo do OpenRouter, é só mudar aqui.
# "openrouter/free" é o roteador gratuito do próprio
# OpenRouter: ele escolhe sozinho um modelo gratuito que
# esteja livre no momento, o que evita o erro 429 de fila
# cheia de um modelo específico.
# (Modelos anteriores: google/gemma-3n-e4b-it:free saiu do
# ar; google/gemma-4-26b-a4b-it:free deu 429 em 16/12/2026.)
MODELO_IA = "openrouter/free"

# Instrução inicial que define o jeito do bot: quem ele é e
# como deve responder. Vai na frente de toda conversa.
INSTRUCAO_DO_BOT = (
    "Você é o ChatBot, um assistente de conversa no Telegram. "
    "Responda sempre em português brasileiro, de forma direta, "
    "prestativa e amigável. Ajude a pessoa no dia a dia: "
    "dúvidas, ideias, textos, organização e o que mais ela pedir."
)

# Tempo máximo esperando a IA responder, em segundos.
# Passou disso, o bot avisa a pessoa em vez de travar.
TEMPO_LIMITE = 60


# Manda a conversa pra IA e devolve a resposta.
# "historico" é a lista de mensagens da pessoa, no formato
# [{"role": "user", "content": "..."}, {"role": "assistant", ...}].
def gerar_resposta(historico):
    mensagens = [{"role": "system", "content": INSTRUCAO_DO_BOT}] + historico

    try:
        resposta_http = requests.post(
            url=URL_IA,
            headers={
                "Authorization": f"Bearer {CHAVE_API_OPENROUTER}",
                "Content-Type": "application/json",
            },
            json={
                "model": MODELO_IA,
                "messages": mensagens,
            },
            timeout=TEMPO_LIMITE,
        )

    # Sem internet ou IA fora do ar: avisa sem quebrar o bot.
    except requests.RequestException:
        return "Não consegui falar com a IA agora. Tenta de novo em instantes."

    # Log de manutenção no terminal: mostra o status da chamada.
    print("STATUS DA IA:", resposta_http.status_code)

    # Qualquer erro da API vira um aviso simples no chat.
    if resposta_http.status_code != 200:
        return "A IA não respondeu agora. Tenta de novo em instantes."

    dados = resposta_http.json()

    # A resposta da IA vem dentro de "choices", na primeira opção.
    try:
        return dados["choices"][0]["message"]["content"]

    except (KeyError, IndexError, TypeError):
        return "A IA respondeu de um jeito inesperado. Tenta de novo."
