# ============================================================
#  main.py — o ponto de partida do ChatBot
#
#  Confere se as chaves estão no .env e liga o bot.
#  É este arquivo que se executa: python main.py
# ============================================================

from bot.chaves import conferir_chaves
from bot.telegram import iniciar_bot

if __name__ == "__main__":
    faltando = conferir_chaves()

    # Sem chave não tem bot: avisa o que falta e para aqui,
    # em vez de quebrar com erro difícil de entender.
    if faltando:
        print("Faltam chaves no arquivo .env:", ", ".join(faltando))
        print("Copia o .env.exemplo para .env e preenche as duas chaves.")
    else:
        iniciar_bot()
