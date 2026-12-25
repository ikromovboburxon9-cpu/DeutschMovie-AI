
import os
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

BOT_TOKEN = os.getenv("BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🇩🇪 Willkommen bei DeutschMovie AI!\n\n"
        "🎬 Menga video yuboring.\n"
        "Tez orada nemischa subtitr va ovozli tarjima xizmatlari!"
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "📌 Yordam:\n"
        "/start — Botni boshlash\n"
        "/help — Yordam\n\n"
        "Video tarjimasi funksiyasi keyingi bosqichda ulanadi."
    )

async def handle_video(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎬 Videongiz qabul qilindi!\n"
        "Nemischa tarjima xizmati hali ulanmoqda."
    )

def main():
    if not BOT_TOKEN:
        raise RuntimeError("BOT_TOKEN sozlanmagan!")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))
    app.add_handler(MessageHandler(filters.VIDEO, handle_video))

    app.run_polling()

if __name__ == "__main__":
    main()
