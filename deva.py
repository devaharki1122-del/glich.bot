# deva.py
import os
from pyrogram import Client, filters
from pyrogram.types import ChatMemberUpdated
import logging

# === زانیارییەکانی خۆت (ئەمە لە کۆد داخڵ کراوە) ===
API_ID = 32052427
API_HASH = "d9e14b1e99ac33e20d41479a47d2622f"
BOT_TOKEN = "8526442713:AAHlr_7Gwg-NUY4rWPA09fwSHyffANCO5dY"
GROUP_ID = -1002245862071

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Client("Glitch_Rejoin_Bot", api_id=API_ID, api_hash=API_HASH, bot_token=BOT_TOKEN)

@app.on_chat_member_updated()
async def monitor_leaves(client: Client, event: ChatMemberUpdated):
    if event.chat.id != GROUP_ID:
        return
    if event.old_chat_member and not event.new_chat_member:
        user = event.old_chat_member.user
        user_id = user.id
        username = f"@{user.username}" if user.username else f"ID: {user_id}"
        logger.info(f"User {username} left or was removed.")
        try:
            await client.add_chat_members(GROUP_ID, user_id)
            logger.info(f"✅ Re-invited {username}")
        except Exception as e:
            logger.error(f"❌ Failed to re-invite {username}: {e}")

if __name__ == "__main__":
    logger.info("🚀 Glitch Rejoin Bot is starting...")
    app.run()