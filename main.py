from telethon import TelegramClient
from apscheduler.schedulers.asyncio import AsyncIOScheduler
import asyncio

api_id = 34846546  # replace
api_hash = "f804e618e91bfb3ca1c85f5b5bdac3c8"

group_username = "its_rapunzel_02"
message = "/like ind 1407590859"

client = TelegramClient("session_name", api_id, api_hash)

async def send_message():
    await client.send_message(group_username, message)
    print("Message sent")

async def main():
    await client.start()

    scheduler = AsyncIOScheduler(timezone="Asia/Kolkata")
    scheduler.add_job(send_message, "cron", hour=22, minute=0)

    scheduler.start()

    print("Bot running...")

    while True:
        await asyncio.sleep(60)

with client:
    client.loop.run_until_complete(main())
