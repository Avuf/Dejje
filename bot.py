import requests
from telegram import Bot
from telegram.ext import ApplicationBuilder, ContextTypes
import asyncio

BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"
CHANNEL_ID = "@your_channel_username"
CRYPTO_API_KEY = "YOUR_CRYPTOPANIC_API_KEY"

bot = Bot(token=BOT_TOKEN)

async def send_crypto_news(context: ContextTypes.DEFAULT_TYPE):
    url = f"https://cryptopanic.com/api/v1/posts/?auth_token={CRYPTO_API_KEY}&public=true"
    response = requests.get(url).json()

    for news in response["results"][:1]:
        msg = f"🚀 *Crypto News*\n\n📰 {news['title']}\n🔗 {news['url']}"
        await bot.send_message(chat_id=CHANNEL_ID, text=msg, parse_mode="Markdown")

async def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.job_queue.run_repeating(send_crypto_news, interval=3600, first=10)
    await app.initialize()
    await app.start()
    await asyncio.Event().wait()

asyncio.run(main())
