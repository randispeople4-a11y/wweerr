EMOJI = {
    "music": "🎵",
    "play": "▶️",
    "pause": "⏸️",
    "stop": "⏹️",
    "skip": "⏭️",
    "previous": "⏮️",
    "shuffle": "🔀",
    "repeat": "🔁",
    "volume": "🔊",
    "queue": "📋",
    "album": "💿",
    "artist": "👤",
    "duration": "⏱️",
    "search": "🔍",
    
    "shield": "🛡️",
    "warning": "⚠️",
    "ban": "🔨",
    "kick": "👢",
    "mute": "🔇",
    "lock": "🔒",
    "unlock": "🔓",
    "check": "✅",
    "cross": "❌",
    "info": "ℹ️",
    
    "users": "👥",
    "user": "👤",
    "crown": "👑",
    "star": "⭐",
    "wave": "👋",
    "goodbye": "👋",
    
    "stats": "📊",
    "chart": "📈",
    "trophy": "🏆",
    "medal": "🎖️",
    
    "sticker": "🎨",
    "image": "🖼️",
    "gif": "🎬",
    
    "settings": "⚙️",
    "tools": "🔧",
    "refresh": "🔄",
    "save": "💾",
    "delete": "🗑️",
    
    "fun": "🎯",
    "dice": "🎲",
    "poll": "📊",
    "reminder": "⏰",
    
    "help": "❓",
    "docs": "📚",
    "support": "💬",
    "bot": "🤖",
    "rocket": "🚀",
    "fire": "🔥",
    "sparkles": "✨",
    "diamond": "💎",
}

THEMES = {
    "dark": {
        "primary": "#2b2d31",
        "secondary": "#1e1f22",
        "accent": "#5865f2",
        "text": "#f2f3f5",
        "muted": "#80848e",
    },
    "light": {
        "primary": "#ffffff",
        "secondary": "#f2f3f5",
        "accent": "#5865f2",
        "text": "#2b2d31",
        "muted": "#80848e",
    },
}

HELP_CATEGORIES = {
    "music": "Music Commands",
    "admin": "Admin & Moderation",
    "protection": "Group Protection",
    "welcome": "Welcome System",
    "stickers": "Stickers & Media",
    "stats": "Statistics",
    "fun": "Fun & Engagement",
    "config": "Configuration",
    "info": "Information",
}

LANGUAGES = {
    "en": "English",
    "es": "Español",
    "fr": "Français",
    "de": "Deutsch",
    "it": "Italiano",
    "pt": "Português",
    "ru": "Русский",
}

TIME_UNITS = {
    "s": 1,
    "m": 60,
    "h": 3600,
    "d": 86400,
    "w": 604800,
}

PERMISSIONS = {
    "owner": ["*"],
    "admin": [
        "promote",
        "demote",
        "ban",
        "unban",
        "kick",
        "mute",
        "warn",
        "settings",
        "welcome",
        "protection",
    ],
    "moderator": ["kick", "mute", "warn", "delete"],
    "member": ["play", "queue", "search", "sticker"],
}

REPEAT_MODES = {
    "off": "No Repeat",
    "one": "Repeat One",
    "all": "Repeat All",
}

SEPARATOR = "━━━━━━━━━━━━━━━━━━━"
SEPARATOR_THIN = "─────────────────────"
