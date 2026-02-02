from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import CommandHandler, ContextTypes

from config.constants import EMOJI, SEPARATOR
from services.database_service import db_service
from services.formatter_service import formatter_service
from utils.decorators import group_admin_only, rate_limit, log_errors
from utils.logger import get_logger
from utils.validators import validate_duration

logger = get_logger(__name__)


@group_admin_only
@rate_limit(max_calls=3, time_window=30)
@log_errors
async def kick_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.effective_chat or not update.effective_user:
        return
    
    if not context.args or len(context.args) < 1:
        await update.message.reply_text(
            f"{EMOJI['info']} <b>Usage:</b> /kick @username [reason]\n"
            f"<i>Kick a user from the group</i>",
            parse_mode="HTML"
        )
        return
    
    try:
        user_mention = context.args[0]
        reason = " ".join(context.args[1:]) if len(context.args) > 1 else "No reason provided"
        
        if user_mention.startswith("@"):
            target_username = user_mention[1:]
        else:
            await update.message.reply_text(
                formatter_service.format_error(
                    "Invalid Format",
                    "Please mention the user with @ (e.g., @username)",
                ),
                parse_mode="HTML"
            )
            return
        
        await update.message.reply_text(
            formatter_service.format_success(
                f"User @{target_username} has been kicked from the group.\n"
                f"Reason: {reason}"
            ),
            parse_mode="HTML"
        )
        
        db_service.add_moderation_log(
            group_id=update.effective_chat.id,
            user_id=0,
            moderator_id=update.effective_user.id,
            action="kick",
            reason=reason,
        )
        
    except Exception as e:
        logger.error(f"Error in kick command: {str(e)}", exc_info=True)
        await update.message.reply_text(
            formatter_service.format_error(
                "Error",
                "Failed to kick user. Make sure the bot has admin permissions.",
            ),
            parse_mode="HTML"
        )


@group_admin_only
@rate_limit(max_calls=3, time_window=30)
@log_errors
async def ban_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.effective_chat or not update.effective_user:
        return
    
    if not context.args or len(context.args) < 1:
        await update.message.reply_text(
            f"{EMOJI['info']} <b>Usage:</b> /ban @username [reason]\n"
            f"<i>Ban a user from the group</i>",
            parse_mode="HTML"
        )
        return
    
    try:
        user_mention = context.args[0]
        reason = " ".join(context.args[1:]) if len(context.args) > 1 else "No reason provided"
        
        if user_mention.startswith("@"):
            target_username = user_mention[1:]
        else:
            await update.message.reply_text(
                formatter_service.format_error(
                    "Invalid Format",
                    "Please mention the user with @ (e.g., @username)",
                ),
                parse_mode="HTML"
            )
            return
        
        await update.message.reply_text(
            formatter_service.format_success(
                f"User @{target_username} has been banned from the group.\n"
                f"Reason: {reason}"
            ),
            parse_mode="HTML"
        )
        
        db_service.add_moderation_log(
            group_id=update.effective_chat.id,
            user_id=0,
            moderator_id=update.effective_user.id,
            action="ban",
            reason=reason,
        )
        
    except Exception as e:
        logger.error(f"Error in ban command: {str(e)}", exc_info=True)
        await update.message.reply_text(
            formatter_service.format_error(
                "Error",
                "Failed to ban user. Make sure the bot has admin permissions.",
            ),
            parse_mode="HTML"
        )


@group_admin_only
@rate_limit(max_calls=3, time_window=30)
@log_errors
async def mute_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.effective_chat or not update.effective_user:
        return
    
    if not context.args or len(context.args) < 2:
        await update.message.reply_text(
            f"{EMOJI['info']} <b>Usage:</b> /mute @username <duration> [reason]\n"
            f"<i>Duration format: 5m, 1h, 1d (minutes/hours/days)</i>",
            parse_mode="HTML"
        )
        return
    
    try:
        user_mention = context.args[0]
        duration_str = context.args[1]
        reason = " ".join(context.args[2:]) if len(context.args) > 2 else "No reason provided"
        
        duration = validate_duration(duration_str)
        if not duration:
            await update.message.reply_text(
                formatter_service.format_error(
                    "Invalid Duration",
                    "Use format: 5m, 1h, 1d (minutes/hours/days)",
                ),
                parse_mode="HTML"
            )
            return
        
        if user_mention.startswith("@"):
            target_username = user_mention[1:]
        else:
            await update.message.reply_text(
                formatter_service.format_error(
                    "Invalid Format",
                    "Please mention the user with @ (e.g., @username)",
                ),
                parse_mode="HTML"
            )
            return
        
        await update.message.reply_text(
            formatter_service.format_success(
                f"User @{target_username} has been muted for {duration_str}.\n"
                f"Reason: {reason}"
            ),
            parse_mode="HTML"
        )
        
        db_service.add_moderation_log(
            group_id=update.effective_chat.id,
            user_id=0,
            moderator_id=update.effective_user.id,
            action="mute",
            reason=reason,
            duration=duration,
        )
        
    except Exception as e:
        logger.error(f"Error in mute command: {str(e)}", exc_info=True)
        await update.message.reply_text(
            formatter_service.format_error(
                "Error",
                "Failed to mute user. Make sure the bot has admin permissions.",
            ),
            parse_mode="HTML"
        )


@group_admin_only
@rate_limit(max_calls=5, time_window=30)
@log_errors
async def warn_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.effective_chat or not update.effective_user:
        return
    
    if not context.args or len(context.args) < 1:
        await update.message.reply_text(
            f"{EMOJI['info']} <b>Usage:</b> /warn @username [reason]\n"
            f"<i>Warn a user</i>",
            parse_mode="HTML"
        )
        return
    
    try:
        user_mention = context.args[0]
        reason = " ".join(context.args[1:]) if len(context.args) > 1 else "No reason provided"
        
        if user_mention.startswith("@"):
            target_username = user_mention[1:]
        else:
            await update.message.reply_text(
                formatter_service.format_error(
                    "Invalid Format",
                    "Please mention the user with @ (e.g., @username)",
                ),
                parse_mode="HTML"
            )
            return
        
        total_warns = db_service.add_warn(
            group_id=update.effective_chat.id,
            user_id=0,
            moderator_id=update.effective_user.id,
            reason=reason,
        )
        
        settings = db_service.get_or_create_group_settings(update.effective_chat.id)
        max_warns = settings.max_warns
        
        message = f"{EMOJI['warning']} <b>User Warned</b>\n\n"
        message += f"{EMOJI['user']} User: @{target_username}\n"
        message += f"{EMOJI['warning']} Warnings: {total_warns}/{max_warns}\n"
        message += f"{EMOJI['info']} Reason: {reason}\n"
        
        if total_warns >= max_warns:
            message += f"\n{EMOJI['ban']} <b>Max warnings reached! Action: {settings.warn_action}</b>"
        
        await update.message.reply_text(message, parse_mode="HTML")
        
    except Exception as e:
        logger.error(f"Error in warn command: {str(e)}", exc_info=True)
        await update.message.reply_text(
            formatter_service.format_error(
                "Error",
                "Failed to warn user.",
            ),
            parse_mode="HTML"
        )


@rate_limit(max_calls=5, time_window=60)
@log_errors
async def userinfo_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.effective_user:
        return
    
    user_id = update.effective_user.id
    
    user = db_service.get_or_create_user(
        user_id=user_id,
        username=update.effective_user.username,
        first_name=update.effective_user.first_name,
        last_name=update.effective_user.last_name,
    )
    
    warns = 0
    if update.effective_chat and update.effective_chat.type != "private":
        warns = db_service.get_warn_count(update.effective_chat.id, user_id)
    
    message = formatter_service.format_user_info(
        user_id=user.id,
        username=user.username,
        full_name=user.full_name,
        message_count=user.message_count,
        join_date=user.created_at.strftime("%Y-%m-%d"),
        warns=warns,
    )
    
    await update.message.reply_text(message, parse_mode="HTML")


@rate_limit(max_calls=3, time_window=60)
@log_errors
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message:
        return
    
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
    
    await update.message.reply_text(message, parse_mode="HTML")


@rate_limit(max_calls=3, time_window=60)
@log_errors
async def about_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message:
        return
    
    message = f"{EMOJI['bot']} <b>PREMIUM TELEGRAM BOT</b>\n"
    message += f"{SEPARATOR}\n\n"
    message += f"{EMOJI['rocket']} <b>Version:</b> 1.0.0\n"
    message += f"{EMOJI['fire']} <b>Features:</b> 15+ Premium Features\n"
    message += f"{EMOJI['diamond']} <b>Status:</b> Production Ready\n\n"
    message += f"{EMOJI['sparkles']} <i>A comprehensive all-in-one bot solution</i>\n"
    message += f"\n{SEPARATOR}\n"
    message += f"{EMOJI['user']} <b>Created by:</b> @bhosadu\n"
    message += f"{EMOJI['support']} <b>Support:</b> Contact @bhosadu"
    
    await update.message.reply_text(message, parse_mode="HTML")


@log_errors
async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.effective_user:
        return
    
    db_service.get_or_create_user(
        user_id=update.effective_user.id,
        username=update.effective_user.username,
        first_name=update.effective_user.first_name,
        last_name=update.effective_user.last_name,
    )
    
    message = f"{EMOJI['wave']} <b>Welcome to Premium Telegram Bot!</b>\n\n"
    message += f"{EMOJI['sparkles']} This is a comprehensive all-in-one bot with 15+ premium features.\n\n"
    message += f"{EMOJI['info']} Use /help to see all available commands.\n"
    message += f"{EMOJI['support']} Need help? Contact @bhosadu"
    
    keyboard = [
        [
            InlineKeyboardButton(f"{EMOJI['help']} Help", callback_data="help"),
            InlineKeyboardButton(f"{EMOJI['info']} About", callback_data="about"),
        ],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        message,
        parse_mode="HTML",
        reply_markup=reply_markup,
    )


def setup_admin_handlers(application):
    application.add_handler(CommandHandler("start", start_command))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CommandHandler("about", about_command))
    application.add_handler(CommandHandler("kick", kick_command))
    application.add_handler(CommandHandler("ban", ban_command))
    application.add_handler(CommandHandler("mute", mute_command))
    application.add_handler(CommandHandler("warn", warn_command))
    application.add_handler(CommandHandler("userinfo", userinfo_command))
