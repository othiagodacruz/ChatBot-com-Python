# ============================================================
#  telegram.py — os comandos e as respostas no Telegram
#
#  Liga o bot no Telegram, recebe as mensagens das pessoas,
#  guarda a memória da conversa de cada uma e responde com
#  a IA (bot/sistema.py). Comandos: /start, /ajuda e /limpar.
# ============================================================

import telebot

from .chaves import CHAVE_API_TELEGRAM
from .sistema import gerar_resposta

# Conecta com o bot do Telegram usando o token do .env.
bot = telebot.TeleBot(CHAVE_API_TELEGRAM)

# Memória da conversa de cada pessoa: {id_da_conversa: [mensagens]}.
# É o que faz a IA lembrar do que foi dito antes na conversa.
memoria = {}

# Quantas mensagens guardar por pessoa (ida e volta contam).
# Limita o tamanho pra conversa não crescer sem fim.
LIMITE_MEMORIA = 20

# Texto de apresentação do bot, usado no /start e no /ajuda.
TEXTO_APRESENTACAO = (
    "Olá! Eu sou o ChatBot. 🤖\n\n"
    "Me manda qualquer mensagem que eu respondo na hora: "
    "dúvidas, ideias, ajuda com textos e o que mais precisar "
    "no dia a dia.\n\n"
    "Comandos:\n"
    "/ajuda — mostra esta apresentação\n"
    "/limpar — apaga a memória da nossa conversa e recomeça"
)


# Comando /start: primeira mensagem quando a pessoa abre o bot.
@bot.message_handler(commands=["start"])
def mensagem_boas_vindas(mensagem):
    bot.reply_to(mensagem, TEXTO_APRESENTACAO)


# Comando /ajuda: mostra a apresentação de novo.
@bot.message_handler(commands=["ajuda"])
def mensagem_ajuda(mensagem):
    bot.reply_to(mensagem, TEXTO_APRESENTACAO)


# Comando /limpar: apaga a memória da conversa da pessoa.
@bot.message_handler(commands=["limpar"])
def limpar_memoria(mensagem):
    memoria.pop(mensagem.chat.id, None)
    bot.reply_to(mensagem, "Pronto, apaguei nossa conversa. Pode começar de novo!")


# Foto, áudio, figurinha e afins: o bot só entende texto,
# então avisa em vez de quebrar.
@bot.message_handler(content_types=["photo", "audio", "voice", "sticker", "document", "video"])
def responder_sem_texto(mensagem):
    bot.reply_to(mensagem, "Por enquanto eu só entendo mensagens de texto. Me escreve aí!")


# O coração do bot: toda mensagem de texto cai aqui.
# Guarda na memória, pede a resposta pra IA e envia no chat.
@bot.message_handler(func=lambda m: True)
def responder_mensagens(mensagem):
    conversa = memoria.setdefault(mensagem.chat.id, [])
    conversa.append({"role": "user", "content": mensagem.text})

    # Mantém só as últimas mensagens, pra memória não inchar.
    del conversa[:-LIMITE_MEMORIA]

    # Mostra "digitando..." enquanto a IA pensa.
    bot.send_chat_action(mensagem.chat.id, "typing")

    resposta = gerar_resposta(conversa)

    conversa.append({"role": "assistant", "content": resposta})
    del conversa[:-LIMITE_MEMORIA]

    bot.reply_to(mensagem, resposta)


# Liga o bot e fica ouvindo as mensagens (chamado pelo main.py).
def iniciar_bot():
    print("Bot em funcionamento... (Ctrl+C para parar)")
    bot.infinity_polling()
