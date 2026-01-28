import asyncio

from aiogram import Bot
from aiogram.types import BotCommand

from app.services.logger import get_logger
from app.settings import settings

logger = get_logger(__name__)
WEBHOOK_URL = settings.HOST+settings.WEBHOOK_PATH


async def set_webhook():
    bot = Bot(token=settings.BOT_TOKEN)

    logger.info("Removing old webhook...")
    await bot.delete_webhook(drop_pending_updates=True)
    logger.info("✅ Old webhook removed")

    logger.info(f"Setting new webhook: {WEBHOOK_URL}")
    await bot.set_webhook(
        url=WEBHOOK_URL,
        allowed_updates=[
            "message",
            "edited_message",
            "callback_query",
            "web_app_data"
        ]
    )
    logger.info("✅ Webhook set successfully")

    webhook_info = await bot.get_webhook_info()
    logger.info(f"📡 Webhook info:\n"
                f"  URL: {webhook_info.url}\n"
                f"  Pending updates: {webhook_info.pending_update_count}")

    commands = [
        BotCommand(command="start", description="Start bot"),
        BotCommand(command="login", description="Qayta kod olish"),
    ]
    await bot.set_my_commands(commands)
    logger.info("✅ Bot commands set")

    await bot.session.close()
    logger.info("Bot session closed")


if __name__ == "__main__":
    asyncio.run(set_webhook())
