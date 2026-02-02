from typing import Dict, List, Optional

from config.constants import EMOJI, SEPARATOR, SEPARATOR_THIN
from utils.formatters import format_duration, format_number, truncate_text


class FormatterService:
    @staticmethod
    def format_welcome_message(
        message: str,
        member_name: str,
        group_name: str,
        member_count: int,
        member_id: int = None,
    ) -> str:
        replacements = {
            "{member_name}": member_name,
            "{group_name}": group_name,
            "{member_count}": str(member_count),
            "{member_id}": str(member_id) if member_id else "",
        }
        
        for placeholder, value in replacements.items():
            message = message.replace(placeholder, value)
        
        return message
    
    @staticmethod
    def format_now_playing(
        title: str,
        artist: str = None,
        duration: int = 0,
        current_position: int = 0,
        requester: str = None,
    ) -> str:
        message = f"{EMOJI['music']} <b>NOW PLAYING</b>\n"
        message += f"{SEPARATOR}\n"
        message += f"{EMOJI['music']} <b>Song:</b> {title}\n"
        
        if artist:
            message += f"{EMOJI['artist']} <b>Artist:</b> {artist}\n"
        
        if duration > 0:
            current = format_duration(current_position)
            total = format_duration(duration)
            message += f"{EMOJI['duration']} <b>Duration:</b> {current} / {total}\n"
        
        if requester:
            message += f"{EMOJI['user']} <b>Requested by:</b> {requester}\n"
        
        message += SEPARATOR
        
        return message
    
    @staticmethod
    def format_queue(queue_items: List[Dict], current_page: int = 1, total_pages: int = 1) -> str:
        message = f"{EMOJI['queue']} <b>MUSIC QUEUE</b>\n"
        message += f"{SEPARATOR}\n"
        
        if not queue_items:
            message += f"{EMOJI['info']} <i>Queue is empty</i>\n"
        else:
            for idx, item in enumerate(queue_items, 1):
                title = truncate_text(item.get("title", "Unknown"), 40)
                duration = format_duration(item.get("duration", 0))
                requester = item.get("requester", "Unknown")
                
                if item.get("is_playing"):
                    message += f"{EMOJI['play']} <b>{idx}. {title}</b>\n"
                else:
                    message += f"   {idx}. {title}\n"
                
                message += f"      {EMOJI['duration']} {duration} | {EMOJI['user']} {requester}\n"
        
        message += SEPARATOR
        
        if total_pages > 1:
            message += f"\n<i>Page {current_page}/{total_pages}</i>"
        
        return message
    
    @staticmethod
    def format_user_info(
        user_id: int,
        username: str = None,
        full_name: str = None,
        message_count: int = 0,
        join_date: str = None,
        warns: int = 0,
    ) -> str:
        message = f"{EMOJI['user']} <b>USER INFORMATION</b>\n"
        message += f"{SEPARATOR}\n"
        message += f"{EMOJI['user']} <b>ID:</b> <code>{user_id}</code>\n"
        
        if full_name:
            message += f"{EMOJI['user']} <b>Name:</b> {full_name}\n"
        
        if username:
            message += f"{EMOJI['user']} <b>Username:</b> @{username}\n"
        
        message += f"{EMOJI['chart']} <b>Messages:</b> {format_number(message_count)}\n"
        
        if join_date:
            message += f"{EMOJI['info']} <b>Joined:</b> {join_date}\n"
        
        if warns > 0:
            message += f"{EMOJI['warning']} <b>Warnings:</b> {warns}\n"
        
        message += SEPARATOR
        
        return message
    
    @staticmethod
    def format_group_stats(
        group_name: str,
        member_count: int,
        total_messages: int = 0,
        active_users: int = 0,
    ) -> str:
        message = f"{EMOJI['stats']} <b>GROUP STATISTICS</b>\n"
        message += f"{SEPARATOR}\n"
        message += f"{EMOJI['users']} <b>Group:</b> {group_name}\n"
        message += f"{EMOJI['users']} <b>Members:</b> {format_number(member_count)}\n"
        message += f"{EMOJI['chart']} <b>Messages:</b> {format_number(total_messages)}\n"
        message += f"{EMOJI['user']} <b>Active Users:</b> {format_number(active_users)}\n"
        message += SEPARATOR
        
        return message
    
    @staticmethod
    def format_moderation_action(
        action: str,
        target_user: str,
        moderator: str,
        reason: str = None,
        duration: str = None,
    ) -> str:
        action_emoji = {
            "ban": EMOJI["ban"],
            "kick": EMOJI["kick"],
            "mute": EMOJI["mute"],
            "warn": EMOJI["warning"],
            "unban": EMOJI["unlock"],
        }.get(action.lower(), EMOJI["shield"])
        
        message = f"{action_emoji} <b>{action.upper()}</b>\n"
        message += f"{SEPARATOR_THIN}\n"
        message += f"{EMOJI['user']} <b>User:</b> {target_user}\n"
        message += f"{EMOJI['shield']} <b>Moderator:</b> {moderator}\n"
        
        if reason:
            message += f"{EMOJI['info']} <b>Reason:</b> {reason}\n"
        
        if duration:
            message += f"{EMOJI['duration']} <b>Duration:</b> {duration}\n"
        
        message += SEPARATOR_THIN
        
        return message
    
    @staticmethod
    def format_error(error_type: str, message: str, suggestion: str = None) -> str:
        text = f"{EMOJI['cross']} <b>{error_type}</b>\n\n"
        text += f"{message}\n"
        
        if suggestion:
            text += f"\n{EMOJI['info']} <i>{suggestion}</i>"
        
        return text
    
    @staticmethod
    def format_success(message: str) -> str:
        return f"{EMOJI['check']} <b>Success</b>\n\n{message}"


formatter_service = FormatterService()
