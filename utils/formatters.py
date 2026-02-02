import datetime
from typing import Optional


def format_duration(seconds: int) -> str:
    hours, remainder = divmod(seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    
    if hours > 0:
        return f"{hours}:{minutes:02d}:{seconds:02d}"
    return f"{minutes}:{seconds:02d}"


def format_number(number: int) -> str:
    if number >= 1_000_000:
        return f"{number / 1_000_000:.1f}M"
    elif number >= 1_000:
        return f"{number / 1_000:.1f}K"
    return str(number)


def format_timestamp(timestamp: datetime.datetime, format_str: str = "%Y-%m-%d %H:%M:%S") -> str:
    return timestamp.strftime(format_str)


def format_list(items: list, prefix: str = "•") -> str:
    return "\n".join([f"{prefix} {item}" for item in items])


def format_progress_bar(current: int, total: int, length: int = 20) -> str:
    if total == 0:
        return "▱" * length
    
    filled = int((current / total) * length)
    bar = "▰" * filled + "▱" * (length - filled)
    percentage = int((current / total) * 100)
    return f"{bar} {percentage}%"


def truncate_text(text: str, max_length: int = 50, suffix: str = "...") -> str:
    if len(text) <= max_length:
        return text
    return text[:max_length - len(suffix)] + suffix


def escape_markdown(text: str) -> str:
    escape_chars = ['_', '*', '[', ']', '(', ')', '~', '`', '>', '#', '+', '-', '=', '|', '{', '}', '.', '!']
    for char in escape_chars:
        text = text.replace(char, f"\\{char}")
    return text


def format_user_mention(user_id: int, username: Optional[str] = None, full_name: Optional[str] = None) -> str:
    if username:
        return f"@{username}"
    elif full_name:
        return f"[{full_name}](tg://user?id={user_id})"
    return f"User {user_id}"
