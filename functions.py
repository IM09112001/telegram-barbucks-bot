from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler


import markups as mrk


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.chat_id
    await update.message.reply_text(
        text="Hello darling, let’s get started Barbucks bot ☕️.",
        reply_markup=mrk.order_button()
    )


async def sticker(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print(update.message.sticker)
    await update.message.reply_text(
        text="Button for Ismoil",
        reply_markup=mrk.button_for_ismoil()
    )