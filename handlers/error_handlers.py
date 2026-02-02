import html
import json
import traceback

from telegram import Update
from telegram.ext import ContextTypes

from config import settings
from config.constants import EMOJI
from utils.logger import get_logger

logger = get_logger(__name__)


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger.error(f"Exception while handling an update: {context.error}", exc_info=context.error)
    
    tb_list = traceback.format_exception(None, context.error, context.error.__traceback__)
    tb_string = "".join(tb_list)
    
    update_str = update.to_dict() if isinstance(update, Update) else str(update)
    
    error_message = (
        f"An exception was raised while handling an update\n"
        f"<pre>update = {html.escape(json.dumps(update_str, indent=2, ensure_ascii=False))}</pre>\n\n"
        f"<pre>context.chat_data = {html.escape(str(context.chat_data))}</pre>\n\n"
        f"<pre>context.user_data = {html.escape(str(context.user_data))}</pre>\n\n"
        f"<pre>{html.escape(tb_string)}</pre>"
    )
    
    if settings.telegram_logging_channel:
        try:
            await context.bot.send_message(
                chat_id=settings.telegram_logging_channel,
                text=error_message[:4096],
                parse_mode="HTML",
            )
        except Exception as e:
            logger.error(f"Failed to send error to logging channel: {str(e)}")
    
    if isinstance(update, Update) and update.effective_message:
        try:
            await update.effective_message.reply_text(
                f"{EMOJI['cross']} <b>An Error Occurred</b>\n\n"
                f"Something went wrong while processing your request.\n"
                f"The error has been logged and will be investigated.\n\n"
                f"{EMOJI['support']} If this persists, contact @bhosadu",
                parse_mode="HTML",
            )
        except Exception as e:
            logger.error(f"Failed to send error message to user: {str(e)}")
