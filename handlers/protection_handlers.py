from telegram import Update
from telegram.ext import MessageHandler, filters, ContextTypes

from config import settings
from services.database_service import db_service
from services.protection_service import protection_service
from services.formatter_service import formatter_service
from utils.logger import get_logger

logger = get_logger(__name__)


async def check_message_protection(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.effective_chat or not update.effective_user:
        return
    
    if update.effective_chat.type == "private":
        return
    
    chat_id = update.effective_chat.id
    user_id = update.effective_user.id
    message_text = update.message.text or update.message.caption or ""
    
    try:
        member = await context.bot.get_chat_member(chat_id, user_id)
        if member.status in ["creator", "administrator"]:
            return
    except Exception as e:
        logger.warning(f"Could not check member status: {str(e)}")
    
    group_settings = db_service.get_or_create_group_settings(chat_id)
    
    if group_settings.anti_spam_enabled:
        is_spam = protection_service.check_spam(
            group_id=chat_id,
            user_id=user_id,
            message=message_text,
            limit=group_settings.anti_spam_limit,
            time_window=group_settings.anti_spam_time_window,
        )
        
        if is_spam:
            try:
                await update.message.delete()
                await context.bot.send_message(
                    chat_id=chat_id,
                    text=formatter_service.format_moderation_action(
                        action="Anti-Spam",
                        target_user=update.effective_user.mention_html(),
                        moderator="Auto-Moderation",
                        reason="Spam detected",
                    ),
                    parse_mode="HTML",
                )
                
                db_service.add_moderation_log(
                    group_id=chat_id,
                    user_id=user_id,
                    moderator_id=0,
                    action="spam_delete",
                    reason="Automatic spam detection",
                )
                
                return
            except Exception as e:
                logger.error(f"Failed to delete spam message: {str(e)}")
    
    if group_settings.anti_link_enabled and message_text:
        blocked_link = protection_service.check_links(
            message=message_text,
            allowed_domains=group_settings.allowed_domains or settings.get_allowed_domains(),
        )
        
        if blocked_link:
            try:
                await update.message.delete()
                await context.bot.send_message(
                    chat_id=chat_id,
                    text=formatter_service.format_moderation_action(
                        action="Anti-Link",
                        target_user=update.effective_user.mention_html(),
                        moderator="Auto-Moderation",
                        reason=f"Unauthorized link: {blocked_link}",
                    ),
                    parse_mode="HTML",
                )
                
                db_service.add_moderation_log(
                    group_id=chat_id,
                    user_id=user_id,
                    moderator_id=0,
                    action="link_delete",
                    reason=f"Blocked link: {blocked_link}",
                )
                
                return
            except Exception as e:
                logger.error(f"Failed to delete link message: {str(e)}")
    
    if group_settings.word_filter_enabled and message_text:
        bad_word = protection_service.check_bad_words(
            message=message_text,
            banned_words=group_settings.banned_words or settings.get_banned_words(),
        )
        
        if bad_word:
            try:
                await update.message.delete()
                await context.bot.send_message(
                    chat_id=chat_id,
                    text=formatter_service.format_moderation_action(
                        action="Word Filter",
                        target_user=update.effective_user.mention_html(),
                        moderator="Auto-Moderation",
                        reason="Message contained prohibited words",
                    ),
                    parse_mode="HTML",
                )
                
                db_service.add_moderation_log(
                    group_id=chat_id,
                    user_id=user_id,
                    moderator_id=0,
                    action="word_filter",
                    reason=f"Bad word detected",
                )
                
                return
            except Exception as e:
                logger.error(f"Failed to delete filtered message: {str(e)}")
    
    if protection_service.is_scam_pattern(message_text):
        try:
            await update.message.delete()
            await context.bot.send_message(
                chat_id=chat_id,
                text=formatter_service.format_moderation_action(
                    action="Scam Detection",
                    target_user=update.effective_user.mention_html(),
                    moderator="Auto-Moderation",
                    reason="Potential scam pattern detected",
                ),
                parse_mode="HTML",
            )
            
            db_service.add_moderation_log(
                group_id=chat_id,
                user_id=user_id,
                moderator_id=0,
                action="scam_delete",
                reason="Scam pattern detected",
            )
        except Exception as e:
            logger.error(f"Failed to delete scam message: {str(e)}")


async def handle_new_member(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.message or not update.effective_chat or not update.message.new_chat_members:
        return
    
    chat_id = update.effective_chat.id
    group_settings = db_service.get_or_create_group_settings(chat_id)
    
    is_raid = protection_service.check_raid(
        group_id=chat_id,
        threshold=group_settings.raid_mode_threshold,
        time_window=60,
    )
    
    if is_raid and group_settings.raid_mode_enabled:
        for member in update.message.new_chat_members:
            try:
                await context.bot.ban_chat_member(chat_id, member.id)
                logger.warning(f"Raid mode: Banned new member {member.id} in group {chat_id}")
            except Exception as e:
                logger.error(f"Failed to ban member during raid: {str(e)}")
        
        await update.message.reply_text(
            f"🛡️ <b>Raid Mode Active</b>\n\n"
            f"Multiple users joined quickly. New member was automatically banned.\n"
            f"Use /protection to manage settings.",
            parse_mode="HTML"
        )
        return
    
    if not group_settings.welcome_enabled:
        return
    
    for member in update.message.new_chat_members:
        if member.is_bot:
            continue
        
        db_service.get_or_create_user(
            user_id=member.id,
            username=member.username,
            first_name=member.first_name,
            last_name=member.last_name,
        )
        
        welcome_text = group_settings.welcome_message or settings.default_welcome_message
        welcome_text = formatter_service.format_welcome_message(
            message=welcome_text,
            member_name=member.first_name or member.username or f"User {member.id}",
            group_name=update.effective_chat.title or "this group",
            member_count=await context.bot.get_chat_member_count(chat_id),
            member_id=member.id,
        )
        
        try:
            sent_message = await update.message.reply_text(
                welcome_text,
                parse_mode="HTML",
            )
            
            if group_settings.welcome_delete_timeout > 0:
                context.job_queue.run_once(
                    lambda ctx: sent_message.delete(),
                    group_settings.welcome_delete_timeout,
                )
        except Exception as e:
            logger.error(f"Failed to send welcome message: {str(e)}")


async def track_user_activity(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    if not update.effective_user:
        return
    
    try:
        db_service.increment_user_message_count(update.effective_user.id)
    except Exception as e:
        logger.error(f"Failed to track user activity: {str(e)}")


def setup_protection_handlers(application):
    application.add_handler(
        MessageHandler(
            filters.TEXT & ~filters.COMMAND,
            check_message_protection,
        ),
        group=1,
    )
    
    application.add_handler(
        MessageHandler(
            filters.StatusUpdate.NEW_CHAT_MEMBERS,
            handle_new_member,
        )
    )
    
    application.add_handler(
        MessageHandler(
            filters.ALL,
            track_user_activity,
        ),
        group=10,
    )
