from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from config import settings
from models.user import User
from models.group import Group, GroupSettings
from models.moderation_log import ModerationLog, WarnLog
from models.music import MusicQueue, Playlist
from utils.logger import get_logger

logger = get_logger(__name__)


def get_engine():
    database_url = settings.database_url
    
    if database_url.startswith("postgres://"):
        database_url = database_url.replace("postgres://", "postgresql://", 1)
    
    return create_engine(
        database_url,
        pool_pre_ping=True,
        pool_size=settings.max_connections,
        max_overflow=10,
        echo=settings.enable_debug_logs,
    )


def get_session_maker():
    engine = get_engine()
    return sessionmaker(bind=engine)


def init_db():
    try:
        engine = get_engine()
        
        from models.user import Base as UserBase
        from models.group import Base as GroupBase
        from models.moderation_log import Base as ModerationBase
        from models.music import Base as MusicBase
        
        logger.info("Creating database tables...")
        UserBase.metadata.create_all(engine)
        GroupBase.metadata.create_all(engine)
        ModerationBase.metadata.create_all(engine)
        MusicBase.metadata.create_all(engine)
        
        logger.info("Database tables created successfully")
        return True
    except Exception as e:
        logger.error(f"Failed to initialize database: {str(e)}", exc_info=True)
        raise


def check_db_connection():
    try:
        engine = get_engine()
        with engine.connect() as connection:
            connection.execute("SELECT 1")
        logger.info("Database connection successful")
        return True
    except Exception as e:
        logger.error(f"Database connection failed: {str(e)}", exc_info=True)
        return False
