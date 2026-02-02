import re
import time
from collections import defaultdict
from typing import Dict, List, Optional
from urllib.parse import urlparse

from utils.logger import get_logger
from utils.validators import validate_domain

logger = get_logger(__name__)


class ProtectionService:
    def __init__(self):
        self.spam_tracker: Dict[int, Dict[int, List[float]]] = defaultdict(lambda: defaultdict(list))
        self.message_tracker: Dict[int, Dict[int, List[str]]] = defaultdict(lambda: defaultdict(list))
        self.join_tracker: Dict[int, List[float]] = defaultdict(list)
    
    def check_spam(
        self,
        group_id: int,
        user_id: int,
        message: str,
        limit: int = 5,
        time_window: int = 10,
    ) -> bool:
        current_time = time.time()
        
        self.spam_tracker[group_id][user_id] = [
            t for t in self.spam_tracker[group_id][user_id]
            if current_time - t < time_window
        ]
        
        self.spam_tracker[group_id][user_id].append(current_time)
        
        if len(self.spam_tracker[group_id][user_id]) > limit:
            logger.warning(f"Spam detected from user {user_id} in group {group_id}")
            return True
        
        self.message_tracker[group_id][user_id] = [
            msg for msg in self.message_tracker[group_id][user_id][-10:]
        ]
        
        self.message_tracker[group_id][user_id].append(message)
        
        recent_messages = self.message_tracker[group_id][user_id]
        if len(recent_messages) >= 3:
            if len(set(recent_messages[-3:])) == 1:
                logger.warning(f"Repeated message spam from user {user_id} in group {group_id}")
                return True
        
        return False
    
    def check_links(
        self,
        message: str,
        allowed_domains: List[str] = None,
    ) -> Optional[str]:
        url_pattern = r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+'
        urls = re.findall(url_pattern, message)
        
        if not urls:
            tld_pattern = r'(?:^|\s)([a-zA-Z0-9-]+\.(?:com|org|net|edu|gov|io|co|me|tv|info|biz)(?:/[^\s]*)?)'
            urls = re.findall(tld_pattern, message)
        
        if not urls:
            return None
        
        allowed_domains = allowed_domains or []
        
        for url in urls:
            domain = validate_domain(url)
            if domain:
                is_allowed = False
                for allowed in allowed_domains:
                    if domain == allowed or domain.endswith(f".{allowed}"):
                        is_allowed = True
                        break
                
                if not is_allowed:
                    logger.warning(f"Blocked link detected: {domain}")
                    return url
        
        return None
    
    def check_bad_words(
        self,
        message: str,
        banned_words: List[str] = None,
    ) -> Optional[str]:
        if not banned_words:
            return None
        
        message_lower = message.lower()
        
        for word in banned_words:
            pattern = r'\b' + re.escape(word.lower()) + r'\b'
            if re.search(pattern, message_lower):
                logger.warning(f"Bad word detected: {word}")
                return word
        
        return None
    
    def check_raid(
        self,
        group_id: int,
        threshold: int = 10,
        time_window: int = 60,
    ) -> bool:
        current_time = time.time()
        
        self.join_tracker[group_id] = [
            t for t in self.join_tracker[group_id]
            if current_time - t < time_window
        ]
        
        self.join_tracker[group_id].append(current_time)
        
        if len(self.join_tracker[group_id]) >= threshold:
            logger.warning(f"Raid detected in group {group_id}")
            return True
        
        return False
    
    def is_scam_pattern(self, message: str) -> bool:
        scam_patterns = [
            r'(?i)(?:free|get|claim)\s+(?:nitro|premium|coins|money)',
            r'(?i)click\s+(?:here|this|link)',
            r'(?i)verify\s+(?:your\s+)?account',
            r'(?i)congratulations.*won',
            r'(?i)(?:admin|moderator|support)\s+(?:here|dm)',
            r'@everyone',
            r'(?i)urgent.*action\s+required',
        ]
        
        for pattern in scam_patterns:
            if re.search(pattern, message):
                logger.warning("Scam pattern detected in message")
                return True
        
        return False
    
    def clear_user_spam_data(self, group_id: int, user_id: int) -> None:
        if group_id in self.spam_tracker and user_id in self.spam_tracker[group_id]:
            del self.spam_tracker[group_id][user_id]
        if group_id in self.message_tracker and user_id in self.message_tracker[group_id]:
            del self.message_tracker[group_id][user_id]


protection_service = ProtectionService()
