#!/usr/bin/env python3
import asyncio
import sys

from telegram.ext import Application, ApplicationBuilder

from config import settings
from db.migrations import init_db, check_db_connection
from handlers import (
    setup_admin_handlers,
    setup_config_handlers,
    setup_protection_handlers,
    setup_callback_handlers,
    error_handler,
)
from utils.logger import setup_logger, get_logger

logger = setup_logger("telegram_bot")


def validate_environment() -> bool:
    try:
        settings.validate_required()
        logger.info("Environment validation passed")
        return True
    except Exception as e:
        logger.error(f"Environment validation failed: {str(e)}")
        return False


async def post_init(application: Application) -> None:
    logger.info("Bot initialized successfully")
    logger.info(f"Bot username: @{application.bot.username}")


async def post_shutdown(application: Application) -> None:
    logger.info("Bot shutdown complete")


def main() -> None:
    logger.info("="*60)
    logger.info("Starting Premium Telegram Bot")
    logger.info("="*60)
    
    if not validate_environment():
        logger.critical("Failed to validate environment variables")
        sys.exit(1)
    
    logger.info("Initializing database...")
    try:
        if not check_db_connection():
            logger.warning("Database connection check failed, but continuing...")
        
        init_db()
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.error(f"Database initialization failed: {str(e)}")
        logger.warning("Continuing without database (some features may not work)")
    
    logger.info("Building application...")
    application = (
        ApplicationBuilder()
        .token(settings.telegram_bot_token)
        .concurrent_updates(True)
        .post_init(post_init)
        .post_shutdown(post_shutdown)
        .build()
    )
    
    logger.info("Setting up handlers...")
    setup_admin_handlers(application)
    setup_config_handlers(application)
    setup_protection_handlers(application)
    setup_callback_handlers(application)
    
    application.add_error_handler(error_handler)
    
    logger.info("All handlers registered successfully")
    logger.info("="*60)
    logger.info(f"Bot Name: {settings.bot_name}")
    logger.info(f"Environment: {settings.node_env}")
    logger.info(f"Log Level: {settings.log_level}")
    logger.info(f"Features Enabled:")
    logger.info(f"  - Music: {settings.enable_music}")
    logger.info(f"  - Stickers: {settings.enable_stickers}")
    logger.info(f"  - Protection: {settings.enable_protection}")
    logger.info(f"  - Stats: {settings.enable_stats}")
    logger.info(f"  - Verification: {settings.enable_verification}")
    logger.info("="*60)
    logger.info("Bot is now running... Press Ctrl+C to stop")
    logger.info("="*60)
    
    application.run_polling(
        allowed_updates=Update.ALL_TYPES,
        drop_pending_updates=True,
    )


if __name__ == "__main__":
    try:
        from telegram import Update
        main()
    except KeyboardInterrupt:
        logger.info("Received interrupt signal, shutting down gracefully...")
    except Exception as e:
        logger.critical(f"Fatal error: {str(e)}", exc_info=True)
        sys.exit(1)
