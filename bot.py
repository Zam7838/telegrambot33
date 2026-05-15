import os
import asyncio
import logging
import re
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

# AMBIL TOKEN DARI SERVER (Lebih Aman)
TOKEN = os.getenv("BOT_TOKEN")

# ... (sisa kode moderate dan BANNED_WORDS sama seperti sebelumnya) ...

async def main():
    print("--- SEDANG MEMULAI BOT DI SERVER ---")
    
    if not TOKEN:
        print("ERROR: BOT_TOKEN tidak ditemukan di Environment Variables!")
        return

    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), moderate))
    
    print("BOT BERHASIL ONLINE!")
    
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    
    while True:
        await asyncio.sleep(1000)

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except Exception as e:
        print(f"FATAL ERROR: {e}")