# 🤖 Premium Telegram Bot - All-in-One Solution

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://python.org)
[![Railway](https://img.shields.io/badge/Deploy-Railway-blueviolet.svg)](https://railway.app)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **A comprehensive, production-ready Telegram bot that consolidates 15+ premium features into one powerful solution.**

Created with ❤️ by [@bhosadu](https://t.me/bhosadu)

---

## ✨ Features

### 🎵 Music Features (Coming Soon)
- High-quality audio streaming from YouTube & Spotify
- Queue management with visual representation
- Album art display in now-playing cards
- Support for playlists, albums, and direct URLs
- Volume control, shuffle, repeat modes

### 🛡️ Group Protection
- **Anti-Spam**: Detect repeated messages and rapid typing
- **Anti-Link**: Block/whitelist domains (configurable)
- **Anti-Raid**: Rate limit new members, detect bot raids
- **Word Filter**: Customizable bad word detection
- **Anti-Scam**: Detect phishing links and suspicious patterns
- **Auto-Moderation**: Automatic enforcement of rules

### 👥 Group Management
- **Welcome System**: Custom welcome messages with variables
- **Moderation Tools**: Kick, ban, mute, warn users
- **Permissions**: Granular permission system
- **User Tracking**: Track message counts and activity
- **Moderation Logs**: Full audit trail of all actions

### 📊 Statistics & Analytics
- Group statistics (members, activity, etc.)
- Individual user statistics
- Activity tracking and history

### ⚙️ Customization
- Configurable command prefix
- Custom welcome messages with dynamic variables
- Per-group settings
- Theme support (dark/light)
- Multi-language ready

---

## 🚀 Quick Start (5 Minutes)

### Prerequisites
- Python 3.11 or higher
- A Telegram Bot Token (get from [@BotFather](https://t.me/BotFather))
- PostgreSQL database (optional, uses SQLite by default)
- Redis (optional, for caching)

### Local Development Setup

1. **Clone the repository**
```bash
git clone <your-repo-url>
cd premium-telegram-bot
```

2. **Create and configure environment**
```bash
cp .env.example .env
# Edit .env and add your TELEGRAM_BOT_TOKEN
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Run the bot**
```bash
python main.py
```

### Docker Setup (Recommended)

1. **Clone and configure**
```bash
git clone <your-repo-url>
cd premium-telegram-bot
cp .env.example .env
# Edit .env and add your configuration
```

2. **Start with Docker Compose**
```bash
docker-compose up -d
```

3. **View logs**
```bash
docker-compose logs -f bot
```

---

## 🚂 Railway Deployment (One-Click)

### Step-by-Step Railway Deployment

1. **Fork this repository** to your GitHub account

2. **Sign up on Railway**
   - Go to [railway.app](https://railway.app)
   - Sign in with GitHub

3. **Create New Project**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your forked repository

4. **Add PostgreSQL Database**
   - In your project, click "New"
   - Select "Database" → "PostgreSQL"
   - Railway will automatically set `DATABASE_URL`

5. **Add Redis (Optional)**
   - Click "New" → "Database" → "Redis"
   - Railway will automatically set `REDIS_URL`

6. **Configure Environment Variables**
   - Go to your bot service
   - Click "Variables"
   - Add the following required variables:

```env
TELEGRAM_BOT_TOKEN=your_bot_token_here
TELEGRAM_ADMIN_IDS=your_telegram_user_id
```

7. **Deploy**
   - Railway will automatically deploy your bot
   - Check the logs to ensure it's running

8. **Verify**
   - Go to Telegram and start a chat with your bot
   - Send `/start` to test

### Environment Variables for Railway

**Required:**
```env
TELEGRAM_BOT_TOKEN=1234567890:ABCdefGHIjklMNOpqrsTUVwxyz
TELEGRAM_ADMIN_IDS=123456789
```

**Optional (Railway auto-provides if you add databases):**
```env
DATABASE_URL=postgresql://...  # Auto-set by Railway PostgreSQL
REDIS_URL=redis://...          # Auto-set by Railway Redis
```

**Optional Features:**
```env
SPOTIFY_CLIENT_ID=your_spotify_client_id
SPOTIFY_CLIENT_SECRET=your_spotify_client_secret
YOUTUBE_API_KEY=your_youtube_api_key
```

---

## 📚 Command Reference

### Information Commands
- `/start` - Start the bot and see welcome message
- `/help` - Display help menu with all commands
- `/about` - About the bot
- `/userinfo` - Display your user information

### Admin & Moderation (Admin Only)
- `/kick @user [reason]` - Kick a user from the group
- `/ban @user [reason]` - Ban a user from the group
- `/mute @user <duration> [reason]` - Mute a user (e.g., 5m, 1h, 1d)
- `/warn @user [reason]` - Warn a user
- `/settings` - View all group settings

### Configuration (Admin Only)
- `/setwelcome <message>` - Set custom welcome message
- `/setprefix <prefix>` - Change command prefix
- `/togglewelcome` - Enable/disable welcome messages
- `/protection <type>` - Toggle protection features (spam/link/words)

### Welcome Message Variables
Use these in your welcome message:
- `{member_name}` - New member's name
- `{group_name}` - Group name
- `{member_count}` - Total member count
- `{member_id}` - Member's user ID

**Example:**
```
/setwelcome Welcome {member_name} to {group_name}! We now have {member_count} members.
```

---

## ⚙️ Configuration Guide

### Environment Variables

See `.env.example` for a complete list of all configuration options.

**Core Settings:**
```env
# Required
TELEGRAM_BOT_TOKEN=your_token

# Admin user IDs (comma-separated)
TELEGRAM_ADMIN_IDS=123456789,987654321

# Database
DATABASE_URL=postgresql://user:pass@host/db  # or sqlite:///bot.db

# Protection Settings
ANTI_SPAM_ENABLED=true
ANTI_SPAM_LIMIT=5
ANTI_SPAM_TIME_WINDOW=10

ANTI_LINK_ENABLED=true
ALLOWED_DOMAINS=instagram.com,youtube.com,twitter.com

WORD_FILTER_ENABLED=true
BANNED_WORDS=word1,word2,word3
```

### Per-Group Configuration

Each group can be configured independently using commands:
- `/settings` - View current settings
- `/setwelcome` - Custom welcome message
- `/setprefix` - Custom command prefix
- `/protection` - Toggle protection features

---

## 🏗️ Project Structure

```
premium-gc-bot/
├── main.py                      # Entry point
├── requirements.txt             # Dependencies
├── Dockerfile                   # Docker container
├── docker-compose.yml          # Local dev setup
├── railway.json                # Railway config
├── .env.example                # Environment template
├── config/
│   ├── settings.py             # Environment configuration
│   └── constants.py            # App constants
├── handlers/
│   ├── admin_handlers.py       # Admin commands
│   ├── config_handlers.py      # Settings commands
│   ├── protection_handlers.py  # Protection & moderation
│   ├── callback_handlers.py    # Button callbacks
│   └── error_handlers.py       # Error handling
├── services/
│   ├── database_service.py     # Database operations
│   ├── cache_manager.py        # Redis caching
│   ├── protection_service.py   # Spam/raid detection
│   └── formatter_service.py    # Message formatting
├── models/
│   ├── user.py                 # User model
│   ├── group.py                # Group model
│   ├── moderation_log.py       # Moderation logs
│   └── music.py                # Music queue model
├── utils/
│   ├── formatters.py           # Premium formatting
│   ├── validators.py           # Input validation
│   ├── logger.py               # Logging setup
│   ├── decorators.py           # Auth/rate limit
│   └── errors.py               # Custom exceptions
└── db/
    └── migrations.py           # Database migrations
```

---

## 🔧 Development

### Running Tests
```bash
pytest tests/ -v
```

### Code Quality
```bash
# Format code
black .

# Sort imports
isort .

# Type checking
mypy .
```

### Database Migrations
The bot automatically creates database tables on first run.

---

## 🐛 Troubleshooting

### Bot doesn't start
1. Check your `TELEGRAM_BOT_TOKEN` is correct
2. Verify all required environment variables are set
3. Check logs: `docker-compose logs -f bot`

### Commands not working
1. Ensure bot is an admin in the group (for admin commands)
2. Check the command prefix with `/settings`
3. Verify user permissions

### Protection features not working
1. Bot must be an admin with delete message permissions
2. Check protection is enabled: `/settings`
3. Toggle features: `/protection spam` or `/protection link`

### Database connection errors
- For Railway: Ensure PostgreSQL plugin is added
- For local: Check `DATABASE_URL` in `.env`
- SQLite fallback is automatic if PostgreSQL unavailable

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

**Created by [@bhosadu](https://t.me/bhosadu)**

---

## 🤝 Support

- **Telegram**: [@bhosadu](https://t.me/bhosadu)
- **Issues**: Open an issue on GitHub
- **Contributions**: Pull requests welcome!

---

## 🎯 Roadmap

- [x] Core bot functionality
- [x] Group protection features
- [x] Welcome system
- [x] Moderation tools
- [x] Database integration
- [x] Railway deployment
- [ ] Music streaming (YouTube/Spotify)
- [ ] Sticker creation tools
- [ ] Advanced statistics
- [ ] User verification system
- [ ] Multi-language support
- [ ] Web dashboard

---

## ⭐ Credits

Special thanks to:
- **@bhosadu** - Creator and maintainer
- Telegram Bot API
- Python Telegram Bot library
- Railway for hosting

---

## 💎 Premium Features

This bot is designed as a premium, all-in-one solution to replace multiple bots:

✅ **Zero Errors** - Production-ready code  
✅ **Railway Optimized** - One-click deployment  
✅ **Beautiful UI** - Premium message formatting  
✅ **Comprehensive** - 15+ features in one bot  
✅ **Well Documented** - Complete guides and examples  
✅ **Active Support** - Contact @bhosadu for help  

---

**Made with ❤️ for the Telegram community**
