import os
from telegram import ReplyKeyboardMarkup, Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    filters,
    ContextTypes,
)

TOKEN = "TOKENINGIZ"

keyboard = [
    ["🧼 Gilam yuvish", "🛋 Mebel yuvish"],
    ["🪟 Parda yuvish", "🚘 Joyida xizmat"],
    ["💰 Narxlar", "📍 Lokatsiya"],
    ["📞 Aloqa", "📲 Instagram"],
]

reply_markup = ReplyKeyboardMarkup(
    keyboard,
    resize_keyboard=True
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Assalomu alaykum!\n\nCleanNest xizmatiga xush kelibsiz.",
        reply_markup=reply_markup
    )

async def messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "🧼 Gilam yuvish":
        await update.message.reply_text("Professional gilam yuvish xizmati mavjud.")

    elif text == "🛋 Mebel yuvish":
        await update.message.reply_text("Divan va mebellarni yuvamiz.")

    elif text == "🪟 Parda yuvish":
        await update.message.reply_text("Pardalarni yuvib yetkazib beramiz.")

    elif text == "🚘 Joyida xizmat":
        await update.message.reply_text("Joyiga borib xizmat ko‘rsatamiz.")

    elif text == "💰 Narxlar":
        await update.message.reply_text("Narxlar uchun admin bilan bog‘laning.")

    elif text == "📍 Lokatsiya":
        await update.message.reply_text("Toshkent bo‘ylab xizmat ko‘rsatamiz.")

    elif text == "📞 Aloqa":
        await update.message.reply_text("+998 88 814 40 41")

    elif text == "📲 Instagram":
        await update.message.reply_text("@cleannest.uz")

def main():
    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, messages)
    )

    print("Bot started...")
    app.run_polling()

if name == "main":
    main()