# -AZ-Trading-GPT-
# AZ Trading GPT Telegram Bot

## Lokal ishletme

1. @BotFather vasitesile yeni bot yaradın və token alın.
2. `.env.example` faylını `.env` kimi adlandırın.
3. `.env` faylında `TELEGRAM_BOT_TOKEN` deyerini yazın.
4. Asagıdakı emrleri icra edin:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python bot.py
```

## VPS-de Docker ile ishletme

```bash
docker build -t az-trading-gpt .
docker run --name az-trading-gpt --env-file .env -d az-trading-gpt
docker logs -f az-trading-gpt
```