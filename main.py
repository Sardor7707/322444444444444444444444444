import os
from dotenv import load_dotenv
from telethon import TelegramClient, events
import asyncio
import uuid

# .env faylni yuklash
load_dotenv()

# API ma'lumotlari
API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")

# Qabul qiluvchi kanallar (5 ta)
SOURCE_CHANNELS = [
    int(os.getenv("SOURCE_CHANNEL_1")),
    int(os.getenv("SOURCE_CHANNEL_2")),
    int(os.getenv("SOURCE_CHANNEL_3")),
    int(os.getenv("SOURCE_CHANNEL_4")),
    int(os.getenv("SOURCE_CHANNEL_5")),
]

# Xabar yuboriladigan kanallar (2 ta)
TARGET_CHANNELS = [
    int(os.getenv("TARGET_CHANNEL_1")),
    int(os.getenv("TARGET_CHANNEL_2")),
]

# 🔹 Username filtrlar (maks 10 ta)
USERNAME_FILTERS = {
    "@A_CryptoTrader": "@sardori_888",
    "@JoeCryptoFX": "@sardori_888",
    "@tu_partnership": "@sardori_888",
    "@Crypto_paidsignals": "@sardori_888",
    "@khuncoinadmin": "@sardori_888",
    "@OldUsername6": "@sardori_888",
    "@OldUsername7": "@sardori_888",
    "@OldUsername8": "@sardori_888",
    "@OldUsername9": "@sardori_888",
    "@OldUsername10": "@sardori_888",
}

# 🔹 Session faylini har ishga tushirganda yangi va unik qilib yaratish
SESSION_NAME = f"session_{API_ID}_{uuid.uuid4().hex[:8]}"

# Client yaratish
client = TelegramClient(SESSION_NAME, API_ID, API_HASH)

# Yangi xabar kelganda ishlaydi
@client.on(events.NewMessage(chats=SOURCE_CHANNELS))
async def handler(event):
    text = event.message.message
    new_text = text if text else ""

    # 🔹 Filtrlarni qo‘llash
    for old, new in USERNAME_FILTERS.items():
        new_text = new_text.replace(old, new)

    # Xabarni barcha target kanallarga yuborish
    if new_text:
        for target in TARGET_CHANNELS:
            await client.send_message(target, new_text)

    # Media bo‘lsa
    if event.message.media:
        for target in TARGET_CHANNELS:
            await client.send_file(
                target,
                event.message.media,
                caption=new_text if new_text else ""
            )

# Asosiy ishga tushirish
async def main():
    await client.start()
    print("✅ Forwarder ishga tushdi... Kutyapti... - main.py:76")
    await client.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())
