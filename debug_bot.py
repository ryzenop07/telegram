import asyncio
from pyrogram import Client, filters
from pyrogram.types import Message
import config
from database import init_db, is_user_allowed

init_db()

app = Client("bot_session", api_id=config.API_ID, api_hash=config.API_HASH, bot_token=config.BOT_TOKEN)

@app.on_message(filters.private)
async def catch_all(client, message: Message):
    uid = message.from_user.id if message.from_user else 0
    allowed = is_user_allowed(uid, config.OWNER_ID)
    print(f"MSG from {uid} | allowed={allowed} | text={message.text}")
    await message.reply(f"uid={uid} allowed={allowed}")

print("Debug bot starting...")
asyncio.run(app.run())
