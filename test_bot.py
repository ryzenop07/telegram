import asyncio
from pyrogram import Client, filters
import config

bot = Client(
    "test_bot_session",
    api_id=config.API_ID,
    api_hash=config.API_HASH,
    bot_token=config.BOT_TOKEN,
)

@bot.on_message()
async def catch_all(client, message):
    print(f"MSG RECEIVED: {message.from_user.id} -> {message.text}")
    await message.reply("✅ Bot working!")

asyncio.run(bot.run())
