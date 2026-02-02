import functools
import time
from typing import Callable, Dict, Optional

from telegram import Update
from telegram.ext import ContextTypes

from config import settings
from utils.errors import PermissionError, RateLimitError

rate_limit_tracker: Dict[int, Dict[str, float]] = {}


def admin_only(func: Callable) -> Callable:
    @functools.wraps(func)
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE, *args, **kwargs):
        if not update.effective_user:
            return
        
        user_id = update.effective_user.id
        admin_ids = settings.get_admin_ids()
        
        if user_id not in admin_ids:
            await update.message.reply_text(
                f"❌ <b>Permission Denied</b>\n\n"
                f"This command is only available to bot administrators.",
                parse_mode="HTML"
            )
            return
        
        return await func(update, context, *args, **kwargs)
    
    return wrapper


def group_only(func: Callable) -> Callable:
    @functools.wraps(func)
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE, *args, **kwargs):
        if not update.effective_chat:
            return
        
        if update.effective_chat.type == "private":
            await update.message.reply_text(
                f"❌ <b>Invalid Context</b>\n\n"
                f"This command can only be used in groups.",
                parse_mode="HTML"
            )
            return
        
        return await func(update, context, *args, **kwargs)
    
    return wrapper


def rate_limit(max_calls: int = 5, time_window: int = 60) -> Callable:
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE, *args, **kwargs):
            if not update.effective_user:
                return
            
            user_id = update.effective_user.id
            current_time = time.time()
            
            if user_id not in rate_limit_tracker:
                rate_limit_tracker[user_id] = {}
            
            func_name = func.__name__
            
            if func_name not in rate_limit_tracker[user_id]:
                rate_limit_tracker[user_id][func_name] = []
            
            calls = rate_limit_tracker[user_id][func_name]
            calls = [call_time for call_time in calls if current_time - call_time < time_window]
            
            if len(calls) >= max_calls:
                remaining_time = int(time_window - (current_time - calls[0]))
                await update.message.reply_text(
                    f"⏰ <b>Rate Limited</b>\n\n"
                    f"Please wait {remaining_time} seconds before using this command again.",
                    parse_mode="HTML"
                )
                return
            
            calls.append(current_time)
            rate_limit_tracker[user_id][func_name] = calls
            
            return await func(update, context, *args, **kwargs)
        
        return wrapper
    
    return decorator


def group_admin_only(func: Callable) -> Callable:
    @functools.wraps(func)
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE, *args, **kwargs):
        if not update.effective_chat or not update.effective_user:
            return
        
        if update.effective_chat.type == "private":
            await update.message.reply_text(
                f"❌ <b>Invalid Context</b>\n\n"
                f"This command can only be used in groups.",
                parse_mode="HTML"
            )
            return
        
        chat_id = update.effective_chat.id
        user_id = update.effective_user.id
        
        try:
            member = await context.bot.get_chat_member(chat_id, user_id)
            if member.status not in ["creator", "administrator"]:
                await update.message.reply_text(
                    f"❌ <b>Permission Denied</b>\n\n"
                    f"This command requires administrator privileges.",
                    parse_mode="HTML"
                )
                return
        except Exception as e:
            await update.message.reply_text(
                f"❌ <b>Error</b>\n\n"
                f"Could not verify permissions.",
                parse_mode="HTML"
            )
            return
        
        return await func(update, context, *args, **kwargs)
    
    return wrapper


def log_errors(func: Callable) -> Callable:
    @functools.wraps(func)
    async def wrapper(update: Update, context: ContextTypes.DEFAULT_TYPE, *args, **kwargs):
        try:
            return await func(update, context, *args, **kwargs)
        except Exception as e:
            from utils.logger import get_logger
            logger = get_logger(__name__)
            logger.error(f"Error in {func.__name__}: {str(e)}", exc_info=True)
            
            if update.effective_message:
                await update.effective_message.reply_text(
                    f"❌ <b>An Error Occurred</b>\n\n"
                    f"Something went wrong while processing your request.\n"
                    f"Please try again later.",
                    parse_mode="HTML"
                )
            raise
    
    return wrapper
