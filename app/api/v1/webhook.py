from aiogram.types import Update
from fastapi import Request, APIRouter
from fastapi.responses import JSONResponse
from aiogram.fsm.context import FSMContext
from aiogram.fsm.storage.base import StorageKey

from app.services.bot import bot, dp
from app.services.logger import get_logger
from app.settings import settings

logger = get_logger(__name__)

webhook_router = APIRouter(tags=["Webhook"])


@webhook_router.post(path="/update")
async def webhook(request: Request) -> JSONResponse:
    try:
        update_data = await request.json()
        update = Update(**update_data)

        logger.info(f"Received update: {update.update_id}")

        await dp.feed_update(bot=bot, update=update)

        logger.debug(f"Update {update.update_id} processed successfully")
        return JSONResponse(content={"ok": True}, status_code=200)

    except Exception as e:
        logger.error(f"Webhook error: {str(e)}", exc_info=True)
        return JSONResponse(
            content={"ok": False, "error": str(e)},
            status_code=400
        )