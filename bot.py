from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    CommandHandler,
    ContextTypes,
    filters
)
import logging
import os
from dotenv import load_dotenv
from llm_service import ChatGPT
from database import RedisDB

load_dotenv()
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

gpt = ChatGPT()
db = RedisDB()

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    db.log_user(user.id, user.username)
    await update.message.reply_text(
        f"Hi {user.first_name}! I'm your campus assistant.\n"
        "Send me a message and I'll help you!"
    )

async def help_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/start - Start bot\n"
        "/help - Show help\n"
        "/status - Check your usage"
    )

async def status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    count = db.get_usage(update.effective_user.id)
    await update.message.reply_text(f"You have chatted {count} times.")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    db.log_user(user.id, user.username)
    loading = await update.message.reply_text("Thinking...")
    reply = gpt.submit(update.message.text)
    await loading.edit_text(reply)

def main():
    token = os.getenv("TELEGRAM_ACCESS_TOKEN")
    app = ApplicationBuilder().token(token).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_cmd))
    app.add_handler(CommandHandler("status", status))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

    app.run_polling()

if __name__ == '__main__':
    main()