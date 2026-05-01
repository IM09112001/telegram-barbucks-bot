from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ConversationHandler,
    MessageHandler,
    filters,
)

from config import Config
from functions import (
    start,
    sticker
)


def main() -> None:
    app = Application.builder().token(Config.API_TOKEN).build()
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start", start)],
        states={},
        fallbacks=[],
        per_chat=True,
        # per_message=True

    )
    app.add_handler(conv_handler)
    app.add_handler(CommandHandler('ismoil', sticker))
    app.run_polling()


if __name__ == "__main__":
    main()