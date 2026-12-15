<p align="center">
  <img src="chatbot-icone.png" alt="Logo do ChatBot" width="160">
</p>

<h1 align="center">ChatBot</h1>

<p align="center">
  Bot de conversa para o Telegram, em Python, ligado a uma API de
  inteligência artificial: a pessoa manda mensagem e ele responde
  na hora, direto no aplicativo.
</p>

## O que ele faz

- **Conversa com memória** — lembra das últimas mensagens de cada pessoa, então a conversa tem continuidade.
- **Responde em português brasileiro**, de forma direta e prestativa, ajudando no dia a dia.
- **Comandos** — `/start` e `/ajuda` apresentam o bot; `/limpar` apaga a memória da conversa e recomeça.
- **Não quebra fácil** — se a IA demorar ou falhar, avisa a pessoa com uma mensagem simples; foto, áudio e figurinha recebem um aviso de que ele só entende texto.
- **Chaves protegidas** — token do Telegram e chave da IA ficam no arquivo `.env`, fora do GitHub.

## Tecnologias

- **Python**
- **pyTelegramBotAPI** (`telebot`) — integração com o Telegram
- **OpenRouter** — API de inteligência artificial (modelo gratuito `google/gemma-4-26b-a4b-it:free`, trocável em `bot/sistema.py`)
- **requests** — chamada da API da IA
- **python-dotenv** — leitura das chaves do `.env`

## Estrutura

```
main.py            # ponto de partida: confere as chaves e liga o bot
bot/
  telegram.py      # comandos e respostas no Telegram, memória da conversa
  sistema.py       # integração com a IA pelo OpenRouter
  chaves.py        # leitura das chaves de acesso do .env
requirements.txt   # bibliotecas necessárias
.env.exemplo       # modelo do arquivo de chaves
Prints/            # capturas de tela do projeto
```

O código inteiro é comentado em português, no mesmo padrão dos outros projetos: cada arquivo abre com um mapa do que ele faz, e cada bloco tem sua observação.

## Como rodar

1. Crie um bot com o **@BotFather** no Telegram e copie o token.
2. Crie uma chave gratuita no **OpenRouter** (openrouter.ai → Keys).
3. Copie o `.env.exemplo` para `.env` e preencha as duas chaves:
   ```
   TOKEN_TELEGRAM=seu-token-do-botfather
   OPENROUTER_TOKEN=sua-chave-do-openrouter
   ```
4. Instale as bibliotecas: `pip install -r requirements.txt`
5. Execute: `python main.py`
6. Abra o bot no Telegram e mande uma mensagem.

## Autor

Thiago Felipe da Cruz — [github.com/othiagodacruz](https://github.com/othiagodacruz) · [othiagodacruz.github.io](https://othiagodacruz.github.io)
