from telethon import TelegramClient
import asyncio

api_id = 123456        # ضع API ID
api_hash = "API_HASH_HERE"

INTERVAL_SECONDS = 12 * 60  # 12 دقيقة

def load_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

groups = load_file("groups.txt")
messages = load_file("messages.txt")

client = TelegramClient("session", api_id, api_hash)

async def main():
    await client.start()
    print("البوت يعمل الآن...")

    msg_index = 0

    while True:
        for group in groups:
            try:
                await client.send_message(group, messages[msg_index])
                await asyncio.sleep(5)  # فاصل بسيط بين المجموعات
            except Exception as e:
                print(f"خطأ في {group}: {e}")
                await asyncio.sleep(10)

        msg_index = (msg_index + 1) % len(messages)

        print("تم الإرسال، انتظار 12 دقيقة...")
        await asyncio.sleep(INTERVAL_SECONDS)

with client:
    client.loop.run_until_complete(main())