from telegram import Update
from telegram.ext import CallbackQueryHandler, ContextTypes

from config.constants import EMOJI, SEPARATOR
from utils.logger import get_logger

logger = get_logger(__name__)


async def handle_callback_query(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    query = update.callback_query
    
    if not query:
        return
    
    await query.answer()
    
    callback_data = query.data
    
    if callback_data == "help":
        message = f"{EMOJI['help']} <b>PREMIUM TELEGRAM BOT</b>\n"
        message += f"{SEPARATOR}\n\n"
        
        message += f"{EMOJI['music']} <b>Music Commands</b>\n"
        message += f"<i>Coming Soon</i>\n\n"
        
        message += f"{EMOJI['shield']} <b>Admin & Moderation</b>\n"
        message += f"/kick @user [reason] - Kick user\n"
        message += f"/ban @user [reason] - Ban user\n"
        message += f"/mute @user <duration> - Mute user\n"
        message += f"/warn @user [reason] - Warn user\n"
        message += f"/userinfo - Your information\n\n"
        
        message += f"{EMOJI['settings']} <b>Configuration</b>\n"
        message += f"/settings - View group settings\n"
        message += f"/setwelcome - Set welcome message\n"
        message += f"/setprefix - Change command prefix\n\n"
        
        message += f"{EMOJI['info']} <b>Information</b>\n"
        message += f"/help - This help menu\n"
        message += f"/about - About the bot\n"
        
        message += f"\n{SEPARATOR}\n"
        message += f"{EMOJI['sparkles']} <i>Created by @bhosadu</i>"
        
        await query.edit_message_text(message, parse_mode="HTML")
    
    elif callback_data == "about":
        message = f"{EMOJI['bot']} <b>PREMIUM TELEGRAM BOT</b>\n"
        message += f"{SEPARATOR}\n\n"
        message += f"{EMOJI['rocket']} <b>Version:</b> 1.0.0\n"
        message += f"{EMOJI['fire']} <b>Features:</b> 15+ Premium Features\n"
        message += f"{EMOJI['diamond']} <b>Status:</b> Production Ready\n\n"
        message += f"{EMOJI['sparkles']} <i>A comprehensive all-in-one bot solution</i>\n"
        message += f"\n{SEPARATOR}\n"
        message += f"{EMOJI['user']} <b>Created by:</b> @bhosadu\n"
        message += f"{EMOJI['support']} <b>Support:</b> Contact @bhosadu"
        
        await query.edit_message_text(message, parse_mode="HTML")


def setup_callback_handlers(application):
    application.add_handler(CallbackQueryHandler(handle_callback_query))
