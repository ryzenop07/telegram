from pyrogram import Client, filters
import asyncio
import config

app = Client(
    "test_recv",
    api_id=config.API_ID,
    api_hash=config.API_HASH,
    bot_token=config.BOT_TOKEN,
    in_memory=True
)

@app.on_message()
async def any_msg(client, message):
    print(f"GOT MESSAGE: {message.text} from {message.from_user.id if message.from_user else '?'}")
    await message.reply("✅ Received!")

print("Starting minimal test bot...")
app.run()
