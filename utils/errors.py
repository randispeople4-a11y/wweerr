class BotError(Exception):
    def __init__(self, message: str, details: str = ""):
        self.message = message
        self.details = details
        super().__init__(self.message)


class ValidationError(BotError):
    pass


class PermissionError(BotError):
    pass


class NotFoundError(BotError):
    pass


class APIError(BotError):
    pass


class DatabaseError(BotError):
    pass


class RateLimitError(BotError):
    pass


class ConfigurationError(BotError):
    pass
