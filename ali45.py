import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)
from openai import AsyncOpenAI

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = os.getenv("BOT_TOKEN")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

client = AsyncOpenAI(api_key=OPENAI_API_KEY)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "مرحباً! 🤖 أنا مساعدك الذكي.\n"
        "أرسل لي أي سؤال وسأجيبك."
    )


async def reply_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_message = update.message.text

    try:
        response = await client.responses.create(
            model="gpt-4.1-mini",
            input=user_message
        )

        answer = response.output_text

        await update.message.reply_text(answer)

    except Exception as e:
        logging.error(e)
        await update.message.reply_text(
            "عذراً، حدث خطأ. حاول مرة أخرى."
        )


def main():
    if not BOT_TOKEN or not OPENAI_API_KEY:
        raise ValueError("تأكد من إضافة مفاتيح التشغيل")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))

    app.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            reply_message
        )
    )

    print("البوت يعمل الآن...")
    app.run_polling()


if __name__ == "__main__":
    main()
