import re
from typing import Optional, Tuple
from urllib.parse import urlparse

import validators

from config.constants import TIME_UNITS


def validate_url(url: str) -> bool:
    try:
        result = validators.url(url)
        return result is True
    except Exception:
        return False


def validate_duration(duration_str: str) -> Optional[int]:
    pattern = r'^(\d+)([smhdw])$'
    match = re.match(pattern, duration_str.lower())
    
    if not match:
        return None
    
    value, unit = match.groups()
    return int(value) * TIME_UNITS.get(unit, 0)


def validate_user_id(user_id: str) -> Optional[int]:
    try:
        uid = int(user_id)
        if uid > 0:
            return uid
    except (ValueError, TypeError):
        pass
    return None


def validate_domain(url: str) -> Optional[str]:
    try:
        parsed = urlparse(url)
        domain = parsed.netloc or parsed.path
        domain = domain.split('/')[0]
        if '.' in domain:
            return domain.lower()
    except Exception:
        pass
    return None


def validate_hex_color(color: str) -> bool:
    pattern = r'^#?([A-Fa-f0-9]{6}|[A-Fa-f0-9]{3})$'
    return bool(re.match(pattern, color))


def validate_percentage(value: int, min_val: int = 0, max_val: int = 200) -> bool:
    return min_val <= value <= max_val


def extract_user_mention(text: str) -> Optional[Tuple[Optional[int], Optional[str]]]:
    mention_pattern = r'@(\w+)'
    user_id_pattern = r'\[.*?\]\(tg://user\?id=(\d+)\)'
    
    user_id_match = re.search(user_id_pattern, text)
    if user_id_match:
        return (int(user_id_match.group(1)), None)
    
    mention_match = re.search(mention_pattern, text)
    if mention_match:
        return (None, mention_match.group(1))
    
    return None


def sanitize_filename(filename: str) -> str:
    return re.sub(r'[^\w\s.-]', '', filename).strip()


def is_valid_command(text: str, prefix: str = "/") -> bool:
    if not text.startswith(prefix):
        return False
    
    parts = text[len(prefix):].split()
    if not parts:
        return False
    
    command = parts[0]
    return bool(re.match(r'^[a-zA-Z_][a-zA-Z0-9_]*$', command))
