import os
from typing import List, Optional

from dotenv import load_dotenv
from pydantic_settings import BaseSettings

load_dotenv()


class Settings(BaseSettings):
    telegram_bot_token: str
    telegram_admin_ids: str = ""
    telegram_logging_channel: Optional[str] = None
    
    spotify_client_id: Optional[str] = None
    spotify_client_secret: Optional[str] = None
    youtube_api_key: Optional[str] = None
    giphy_api_key: Optional[str] = None
    
    database_url: str = "sqlite:///telegram_bot.db"
    redis_url: Optional[str] = None
    
    enable_music: bool = True
    enable_stickers: bool = True
    enable_protection: bool = True
    enable_stats: bool = True
    enable_verification: bool = False
    
    bot_prefix: str = "/"
    bot_language: str = "en"
    bot_theme: str = "dark"
    bot_name: str = "Premium GC Bot"
    
    welcome_delete_timeout: int = 30
    welcome_photo_enabled: bool = True
    default_welcome_message: str = "👋 Welcome {member_name} to {group_name}! We now have {member_count} members."
    
    anti_spam_enabled: bool = True
    anti_spam_limit: int = 5
    anti_spam_time_window: int = 10
    
    anti_link_enabled: bool = True
    allowed_domains: str = "instagram.com,youtube.com,twitter.com,telegram.me"
    
    word_filter_enabled: bool = True
    banned_words: str = ""
    
    raid_mode_threshold: int = 10
    raid_mode_time_window: int = 60
    
    max_warns_before_action: int = 3
    warn_action: str = "mute"
    auto_delete_commands: bool = False
    mod_log_enabled: bool = True
    
    default_volume: int = 100
    max_queue_size: int = 50
    allow_duplicates_in_queue: bool = False
    
    port: int = 8080
    node_env: str = "production"
    railway_environment: str = "production"
    
    max_connections: int = 20
    command_cooldown: int = 3
    rate_limit_messages: int = 10
    rate_limit_window: int = 60
    
    log_level: str = "INFO"
    log_file: str = "bot.log"
    enable_debug_logs: bool = False
    
    class Config:
        env_file = ".env"
        case_sensitive = False
    
    def get_admin_ids(self) -> List[int]:
        if not self.telegram_admin_ids:
            return []
        return [int(id.strip()) for id in self.telegram_admin_ids.split(",") if id.strip()]
    
    def get_allowed_domains(self) -> List[str]:
        if not self.allowed_domains:
            return []
        return [domain.strip() for domain in self.allowed_domains.split(",") if domain.strip()]
    
    def get_banned_words(self) -> List[str]:
        if not self.banned_words:
            return []
        return [word.strip().lower() for word in self.banned_words.split(",") if word.strip()]
    
    def validate_required(self) -> None:
        if not self.telegram_bot_token:
            raise ValueError("TELEGRAM_BOT_TOKEN is required in .env file")


settings = Settings()
settings.validate_required()
