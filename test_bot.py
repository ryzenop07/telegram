import asyncio
from pyrogram import Client, filters
from pyrogram.types import Message
import config

app = Client("test_bot", api_id=config.API_ID, api_hash=config.API_HASH, bot_token=config.BOT_TOKEN)

@app.on_message(filters.private)
async def any_msg(client, message: Message):
    print(f"GOT MESSAGE from {message.from_user.id}: {message.text}")
    await message.reply("✅ Bot working!")

print("Starting test bot...")
app.run()
