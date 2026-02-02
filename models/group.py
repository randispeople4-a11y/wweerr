from datetime import datetime

from sqlalchemy import BigInteger, Column, DateTime, Integer, String, Boolean, Text, JSON
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class Group(Base):
    __tablename__ = "groups"
    
    id = Column(BigInteger, primary_key=True)
    title = Column(String, nullable=False)
    type = Column(String, default="group")
    username = Column(String, nullable=True)
    
    member_count = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self) -> str:
        return f"<Group(id={self.id}, title={self.title})>"


class GroupSettings(Base):
    __tablename__ = "group_settings"
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    group_id = Column(BigInteger, unique=True, nullable=False)
    
    prefix = Column(String, default="/")
    language = Column(String, default="en")
    theme = Column(String, default="dark")
    
    welcome_enabled = Column(Boolean, default=True)
    welcome_message = Column(Text, nullable=True)
    welcome_photo_url = Column(String, nullable=True)
    welcome_delete_timeout = Column(Integer, default=30)
    
    goodbye_enabled = Column(Boolean, default=False)
    goodbye_message = Column(Text, nullable=True)
    
    anti_spam_enabled = Column(Boolean, default=True)
    anti_spam_limit = Column(Integer, default=5)
    anti_spam_time_window = Column(Integer, default=10)
    
    anti_link_enabled = Column(Boolean, default=False)
    allowed_domains = Column(JSON, default=list)
    
    word_filter_enabled = Column(Boolean, default=False)
    banned_words = Column(JSON, default=list)
    
    raid_mode_enabled = Column(Boolean, default=False)
    raid_mode_threshold = Column(Integer, default=10)
    
    max_warns = Column(Integer, default=3)
    warn_action = Column(String, default="mute")
    
    auto_delete_commands = Column(Boolean, default=False)
    mod_log_enabled = Column(Boolean, default=True)
    
    verification_enabled = Column(Boolean, default=False)
    verification_timeout = Column(Integer, default=300)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def __repr__(self) -> str:
        return f"<GroupSettings(group_id={self.group_id})>"
