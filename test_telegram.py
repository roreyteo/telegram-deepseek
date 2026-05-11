import os
from telegram.ext import Application, MessageHandler, filters
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")

async def echo(update, context):
    await update.message.reply_text("Bot funcionando correctamente. Recibí: " + update.message.text)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    print("Bot de prueba iniciado...")
    app.run_polling()

if __name__ == "__main__":
    main()
