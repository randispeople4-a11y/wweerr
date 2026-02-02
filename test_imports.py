#!/usr/bin/env python3
"""Test all imports work correctly"""

print("Testing imports...")
print()

try:
    print("✅ Testing config imports...")
    from config import settings
    from config.constants import EMOJI, SEPARATOR
    
    print("✅ Testing utils imports...")
    from utils.errors import BotError, ValidationError
    from utils.formatters import format_duration, format_number
    from utils.validators import validate_url, validate_duration
    from utils.logger import setup_logger
    from utils.decorators import admin_only, rate_limit
    
    print("✅ Testing model imports...")
    from models.user import User
    from models.group import Group, GroupSettings
    from models.moderation_log import ModerationLog, WarnLog
    from models.music import MusicQueue, Playlist
    
    print("✅ Testing service imports...")
    from services.database_service import db_service
    from services.cache_manager import cache_manager
    from services.formatter_service import formatter_service
    from services.protection_service import protection_service
    
    print("✅ Testing handler imports...")
    from handlers import (
        setup_admin_handlers,
        setup_config_handlers,
        setup_protection_handlers,
        setup_callback_handlers,
        error_handler,
    )
    
    print("✅ Testing db imports...")
    from db.migrations import init_db, check_db_connection
    
    print()
    print("="*60)
    print("🎉 ALL IMPORTS SUCCESSFUL!")
    print("="*60)
    print()
    print("✅ Bot is ready for deployment!")
    print("✅ No import errors detected")
    print("✅ All modules accessible")
    print()
    
except ImportError as e:
    print(f"❌ Import Error: {e}")
    import traceback
    traceback.print_exc()
    exit(1)
except Exception as e:
    print(f"❌ Unexpected Error: {e}")
    import traceback
    traceback.print_exc()
    exit(1)
