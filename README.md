# Telegram Barbucks Bot

A Telegram bot for the Barbucks coffee shop that lets customers browse and order coffee via a Telegram Web App interface.

## Overview

The bot presents an inline "Order coffee" button that opens a Web App (mini-app) inside Telegram. Customers interact with the shop's frontend directly from the chat. Built with `python-telegram-bot` v20 using async polling.

## Tech Stack

- Python 3.10+
- [python-telegram-bot](https://github.com/python-telegram-bot/python-telegram-bot) v20.3
- python-dotenv
- Telegram Web App (mini-app) served via ngrok / any HTTPS URL

## Prerequisites

- Python 3.10+
- A Telegram Bot token from [@BotFather](https://t.me/BotFather)
- An HTTPS URL for the Web App frontend (ngrok, Railway, Vercel, etc.)

## Setup

```bash
git clone https://github.com/IM09112001/telegram-barbucks-bot.git
cd telegram-barbucks-bot

python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
# Edit .env and set API_TOKEN to your bot token
```

## Configuration

Edit `markups.py` and replace the ngrok URLs with your live Web App URL:

```python
def order_button() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(build_menu([
        InlineKeyboardButton("Order coffee ☕️", web_app=WebAppInfo(url="https://your-webapp-url.com"))
    ], 1))
```

## Usage

```bash
python main.py
```

The bot starts polling. Send `/start` in Telegram to see the order button.

## Project Structure

```
telegram-barbucks-bot/
├── main.py          # Entry point, bot setup and handler registration
├── functions.py     # Command handler functions (start, sticker)
├── markups.py       # Inline keyboard and Web App button builders
├── config.py        # Loads API_TOKEN from .env via python-dotenv
├── requirements.txt
├── .env.example     # Copy to .env and fill in your token
└── index.html       # Web App frontend (served separately)
```

## License

MIT
