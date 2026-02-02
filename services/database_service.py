from contextlib import contextmanager
from datetime import datetime
from typing import List, Optional

from sqlalchemy.orm import Session

from db.migrations import get_session_maker
from models.user import User
from models.group import Group, GroupSettings
from models.moderation_log import ModerationLog, WarnLog
from models.music import MusicQueue, Playlist
from utils.logger import get_logger

logger = get_logger(__name__)


class DatabaseService:
    def __init__(self):
        self.SessionMaker = get_session_maker()
    
    @contextmanager
    def session_scope(self):
        session = self.SessionMaker()
        try:
            yield session
            session.commit()
        except Exception as e:
            session.rollback()
            logger.error(f"Database error: {str(e)}", exc_info=True)
            raise
        finally:
            session.close()
    
    def get_or_create_user(self, user_id: int, username: str = None, first_name: str = None, last_name: str = None) -> User:
        with self.session_scope() as session:
            user = session.query(User).filter_by(id=user_id).first()
            
            if not user:
                user = User(
                    id=user_id,
                    username=username,
                    first_name=first_name,
                    last_name=last_name,
                )
                session.add(user)
                logger.info(f"Created new user: {user_id}")
            else:
                user.username = username
                user.first_name = first_name
                user.last_name = last_name
                user.last_seen = datetime.utcnow()
            
            session.commit()
            session.refresh(user)
            return user
    
    def get_or_create_group(self, group_id: int, title: str, group_type: str = "group", username: str = None) -> Group:
        with self.session_scope() as session:
            group = session.query(Group).filter_by(id=group_id).first()
            
            if not group:
                group = Group(
                    id=group_id,
                    title=title,
                    type=group_type,
                    username=username,
                )
                session.add(group)
                logger.info(f"Created new group: {group_id}")
            else:
                group.title = title
                group.username = username
                group.updated_at = datetime.utcnow()
            
            session.commit()
            session.refresh(group)
            return group
    
    def get_group_settings(self, group_id: int) -> Optional[GroupSettings]:
        with self.session_scope() as session:
            settings = session.query(GroupSettings).filter_by(group_id=group_id).first()
            if settings:
                session.expunge(settings)
            return settings
    
    def get_or_create_group_settings(self, group_id: int) -> GroupSettings:
        with self.session_scope() as session:
            settings = session.query(GroupSettings).filter_by(group_id=group_id).first()
            
            if not settings:
                settings = GroupSettings(group_id=group_id)
                session.add(settings)
                session.commit()
                logger.info(f"Created settings for group: {group_id}")
            
            session.refresh(settings)
            session.expunge(settings)
            return settings
    
    def update_group_settings(self, group_id: int, **kwargs) -> GroupSettings:
        with self.session_scope() as session:
            settings = session.query(GroupSettings).filter_by(group_id=group_id).first()
            
            if not settings:
                settings = GroupSettings(group_id=group_id)
                session.add(settings)
            
            for key, value in kwargs.items():
                if hasattr(settings, key):
                    setattr(settings, key, value)
            
            settings.updated_at = datetime.utcnow()
            session.commit()
            session.refresh(settings)
            session.expunge(settings)
            return settings
    
    def add_moderation_log(self, group_id: int, user_id: int, moderator_id: int, action: str, reason: str = None, duration: int = None) -> ModerationLog:
        with self.session_scope() as session:
            log = ModerationLog(
                group_id=group_id,
                user_id=user_id,
                moderator_id=moderator_id,
                action=action,
                reason=reason,
                duration=duration,
            )
            session.add(log)
            session.commit()
            logger.info(f"Logged moderation action: {action} for user {user_id} in group {group_id}")
            return log
    
    def get_warn_count(self, group_id: int, user_id: int) -> int:
        with self.session_scope() as session:
            warns = session.query(WarnLog).filter_by(
                group_id=group_id,
                user_id=user_id,
                is_active=True
            ).all()
            return sum(warn.warn_count for warn in warns)
    
    def add_warn(self, group_id: int, user_id: int, moderator_id: int, reason: str = None) -> int:
        with self.session_scope() as session:
            warn = WarnLog(
                group_id=group_id,
                user_id=user_id,
                moderator_id=moderator_id,
                reason=reason,
            )
            session.add(warn)
            session.commit()
            
            total_warns = self.get_warn_count(group_id, user_id)
            logger.info(f"User {user_id} warned in group {group_id}. Total warns: {total_warns}")
            return total_warns
    
    def clear_warns(self, group_id: int, user_id: int) -> bool:
        with self.session_scope() as session:
            session.query(WarnLog).filter_by(
                group_id=group_id,
                user_id=user_id,
                is_active=True
            ).update({"is_active": False})
            session.commit()
            logger.info(f"Cleared warns for user {user_id} in group {group_id}")
            return True
    
    def increment_user_message_count(self, user_id: int) -> None:
        with self.session_scope() as session:
            user = session.query(User).filter_by(id=user_id).first()
            if user:
                user.message_count += 1
                user.last_seen = datetime.utcnow()
                session.commit()


db_service = DatabaseService()
