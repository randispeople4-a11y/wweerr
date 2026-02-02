from telegram import Update
from telegram.ext import CommandHandler, ContextTypes

from config.constants import EMOJI, SEPARATOR
from services.database_service import db_service
from services.formatter_service import formatter_service
from utils.decorators import group_admin_only, rate_limit, log_errors
from utils.logger import get_logger

logger = get_logger(__name__)


@group_admin_only
@rate_limit(max_calls=5, time_window=60)
@log_errors
async def settings_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.effective_chat:
        return
    
    settings = db_service.get_or_create_group_settings(update.effective_chat.id)
    
    message = f"{EMOJI['settings']} <b>GROUP SETTINGS</b>\n"
    message += f"{SEPARATOR}\n\n"
    
    message += f"{EMOJI['info']} <b>General</b>\n"
    message += f"Prefix: <code>{settings.prefix}</code>\n"
    message += f"Language: {settings.language}\n"
    message += f"Theme: {settings.theme}\n\n"
    
    message += f"{EMOJI['wave']} <b>Welcome System</b>\n"
    message += f"Enabled: {'✅ Yes' if settings.welcome_enabled else '❌ No'}\n"
    message += f"Delete After: {settings.welcome_delete_timeout}s\n\n"
    
    message += f"{EMOJI['shield']} <b>Protection</b>\n"
    message += f"Anti-Spam: {'✅ Enabled' if settings.anti_spam_enabled else '❌ Disabled'}\n"
    message += f"Anti-Link: {'✅ Enabled' if settings.anti_link_enabled else '❌ Disabled'}\n"
    message += f"Word Filter: {'✅ Enabled' if settings.word_filter_enabled else '❌ Disabled'}\n\n"
    
    message += f"{EMOJI['warning']} <b>Moderation</b>\n"
    message += f"Max Warnings: {settings.max_warns}\n"
    message += f"Warn Action: {settings.warn_action}\n"
    message += f"Mod Logs: {'✅ Enabled' if settings.mod_log_enabled else '❌ Disabled'}\n"
    
    message += f"\n{SEPARATOR}\n"
    message += f"{EMOJI['info']} <i>Use /setwelcome, /setprefix to configure</i>"
    
    await update.message.reply_text(message, parse_mode="HTML")


@group_admin_only
@rate_limit(max_calls=3, time_window=60)
@log_errors
async def setwelcome_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.effective_chat:
        return
    
    if not context.args:
        await update.message.reply_text(
            f"{EMOJI['info']} <b>Usage:</b> /setwelcome <message>\n\n"
            f"<b>Variables:</b>\n"
            f"<code>{{member_name}}</code> - New member's name\n"
            f"<code>{{group_name}}</code> - Group name\n"
            f"<code>{{member_count}}</code> - Total members\n\n"
            f"<b>Example:</b>\n"
            f"<code>/setwelcome Welcome {{member_name}} to {{group_name}}!</code>",
            parse_mode="HTML"
        )
        return
    
    welcome_message = " ".join(context.args)
    
    db_service.update_group_settings(
        group_id=update.effective_chat.id,
        welcome_message=welcome_message,
        welcome_enabled=True,
    )
    
    await update.message.reply_text(
        formatter_service.format_success(
            f"Welcome message has been set!\n\n<b>Preview:</b>\n{welcome_message}"
        ),
        parse_mode="HTML"
    )


@group_admin_only
@rate_limit(max_calls=3, time_window=60)
@log_errors
async def setprefix_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.effective_chat:
        return
    
    if not context.args or len(context.args[0]) > 5:
        await update.message.reply_text(
            f"{EMOJI['info']} <b>Usage:</b> /setprefix <prefix>\n"
            f"<i>Prefix must be 1-5 characters</i>\n\n"
            f"<b>Examples:</b> / ! . #",
            parse_mode="HTML"
        )
        return
    
    prefix = context.args[0]
    
    db_service.update_group_settings(
        group_id=update.effective_chat.id,
        prefix=prefix,
    )
    
    await update.message.reply_text(
        formatter_service.format_success(
            f"Command prefix has been changed to: <code>{prefix}</code>\n\n"
            f"<i>Example: {prefix}help</i>"
        ),
        parse_mode="HTML"
    )


@group_admin_only
@rate_limit(max_calls=3, time_window=60)
@log_errors
async def toggle_welcome_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.effective_chat:
        return
    
    settings = db_service.get_or_create_group_settings(update.effective_chat.id)
    new_status = not settings.welcome_enabled
    
    db_service.update_group_settings(
        group_id=update.effective_chat.id,
        welcome_enabled=new_status,
    )
    
    status_text = "enabled" if new_status else "disabled"
    emoji_status = "✅" if new_status else "❌"
    
    await update.message.reply_text(
        formatter_service.format_success(
            f"Welcome messages have been {status_text} {emoji_status}"
        ),
        parse_mode="HTML"
    )


@group_admin_only
@rate_limit(max_calls=3, time_window=60)
@log_errors
async def toggle_protection_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.effective_chat:
        return
    
    if not context.args or context.args[0].lower() not in ["spam", "link", "words"]:
        await update.message.reply_text(
            f"{EMOJI['info']} <b>Usage:</b> /protection <type>\n\n"
            f"<b>Types:</b>\n"
            f"• spam - Anti-spam protection\n"
            f"• link - Anti-link protection\n"
            f"• words - Word filter\n\n"
            f"<b>Example:</b> <code>/protection spam</code>",
            parse_mode="HTML"
        )
        return
    
    protection_type = context.args[0].lower()
    settings = db_service.get_or_create_group_settings(update.effective_chat.id)
    
    if protection_type == "spam":
        new_status = not settings.anti_spam_enabled
        db_service.update_group_settings(
            group_id=update.effective_chat.id,
            anti_spam_enabled=new_status,
        )
        feature = "Anti-Spam"
    elif protection_type == "link":
        new_status = not settings.anti_link_enabled
        db_service.update_group_settings(
            group_id=update.effective_chat.id,
            anti_link_enabled=new_status,
        )
        feature = "Anti-Link"
    else:
        new_status = not settings.word_filter_enabled
        db_service.update_group_settings(
            group_id=update.effective_chat.id,
            word_filter_enabled=new_status,
        )
        feature = "Word Filter"
    
    status_text = "enabled" if new_status else "disabled"
    emoji_status = "✅" if new_status else "❌"
    
    await update.message.reply_text(
        formatter_service.format_success(
            f"{feature} has been {status_text} {emoji_status}"
        ),
        parse_mode="HTML"
    )


def setup_config_handlers(application):
    application.add_handler(CommandHandler("settings", settings_command))
    application.add_handler(CommandHandler("setwelcome", setwelcome_command))
    application.add_handler(CommandHandler("setprefix", setprefix_command))
    application.add_handler(CommandHandler("togglewelcome", toggle_welcome_command))
    application.add_handler(CommandHandler("protection", toggle_protection_command))
