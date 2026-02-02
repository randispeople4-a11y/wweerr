from .admin_handlers import setup_admin_handlers
from .config_handlers import setup_config_handlers
from .protection_handlers import setup_protection_handlers
from .callback_handlers import setup_callback_handlers
from .error_handlers import error_handler

__all__ = [
    "setup_admin_handlers",
    "setup_config_handlers",
    "setup_protection_handlers",
    "setup_callback_handlers",
    "error_handler",
]
