# 🚀 Quick Start Guide

Get your Premium Telegram Bot running in **5 minutes**!

---

## Option 1: Railway (Recommended - Easiest)

### 1. Get Your Bot Token

1. Open Telegram
2. Message [@BotFather](https://t.me/BotFather)
3. Send `/newbot`
4. Follow instructions
5. Copy your bot token

### 2. Deploy to Railway

[![Deploy on Railway](https://railway.app/button.svg)](https://railway.app)

1. Click the button above
2. Sign in with GitHub
3. Connect your forked repository
4. Add PostgreSQL database (optional but recommended)
5. Add environment variables:
   - `TELEGRAM_BOT_TOKEN`: Your bot token
   - `TELEGRAM_ADMIN_IDS`: Your Telegram user ID

### 3. Get Your User ID

1. Message [@userinfobot](https://t.me/userinfobot)
2. Copy the number it sends
3. Add to `TELEGRAM_ADMIN_IDS` in Railway

### 4. Test Your Bot

1. Find your bot on Telegram
2. Send `/start`
3. You should see a welcome message!

**✅ Done! Your bot is live on Railway!**

---

## Option 2: Docker (For Developers)

### Prerequisites
- Docker installed
- Telegram bot token

### Steps

```bash
# 1. Clone repository
git clone <repo-url>
cd premium-telegram-bot

# 2. Configure environment
cp .env.example .env
nano .env  # Add your TELEGRAM_BOT_TOKEN

# 3. Start with Docker Compose
docker-compose up -d

# 4. Check logs
docker-compose logs -f bot
```

**✅ Bot is running locally!**

---

## Option 3: Local Python

### Prerequisites
- Python 3.11+
- Telegram bot token

### Steps

```bash
# 1. Clone repository
git clone <repo-url>
cd premium-telegram-bot

# 2. Run setup script
chmod +x setup.sh
./setup.sh

# 3. Configure environment
nano .env  # Add your TELEGRAM_BOT_TOKEN

# 4. Run the bot
python main.py
```

**✅ Bot is running locally!**

---

## First Commands to Try

Once your bot is running:

### In Private Chat:
```
/start   - Welcome message
/help    - See all commands
/about   - Bot information
```

### In a Group:
1. Add bot to your group
2. Make bot an admin
3. Try these commands:

```
/settings        - View group settings
/setwelcome      - Set custom welcome
/protection spam - Enable anti-spam
```

---

## Customization

### Welcome Message

```
/setwelcome Welcome {member_name} to {group_name}! 🎉
```

Variables you can use:
- `{member_name}` - New member's name
- `{group_name}` - Your group name
- `{member_count}` - Total members

### Enable Protection

```
/protection spam  - Toggle anti-spam
/protection link  - Toggle anti-link
/protection words - Toggle word filter
```

---

## Troubleshooting

### Bot doesn't respond?

**Check:**
1. Bot token is correct in `.env`
2. Bot is running (check logs)
3. You're sending commands in the right format

**Fix:**
```bash
# Railway: Check deployment logs
# Docker: docker-compose logs -f bot
# Local: Check terminal output
```

### Commands not working in group?

**Fix:**
1. Make sure bot is an **admin** in the group
2. Bot needs these permissions:
   - Delete messages
   - Ban users
   - Restrict members

### Still having issues?

Contact [@bhosadu](https://t.me/bhosadu) on Telegram

---

## Next Steps

### Learn More
- **Full Documentation**: [README.md](README.md)
- **Deployment Guide**: [DEPLOYMENT.md](DEPLOYMENT.md)
- **Contributing**: [CONTRIBUTING.md](CONTRIBUTING.md)

### Add Features
```env
# Add to .env for music features
SPOTIFY_CLIENT_ID=your_id
SPOTIFY_CLIENT_SECRET=your_secret
YOUTUBE_API_KEY=your_key
```

### Monitor Your Bot

**Railway:**
- Dashboard → Your Service → Logs

**Docker:**
```bash
docker-compose logs -f bot
```

**Local:**
Check terminal output

---

## Common Use Cases

### 1. Anti-Spam Group Protection

```bash
# Enable protections
/protection spam
/protection link
/protection words
```

### 2. Custom Welcome Messages

```bash
/setwelcome Welcome {member_name}! Read /rules and enjoy!
```

### 3. Moderation Team

```bash
# Warn users
/warn @username Violating rules

# Mute temporarily
/mute @username 1h Spam

# Ban permanently
/ban @username Multiple violations
```

### 4. Group Settings

```bash
# View all settings
/settings

# Change prefix
/setprefix !

# Now commands use: !help instead of /help
```

---

## Pro Tips

### 1. Set Up Admin Team

Add multiple admin IDs:
```env
TELEGRAM_ADMIN_IDS=123456789,987654321,456789123
```

### 2. Enable All Protections

```env
ANTI_SPAM_ENABLED=true
ANTI_LINK_ENABLED=true
WORD_FILTER_ENABLED=true
```

### 3. Custom Domain Names

Whitelist your own domains:
```env
ALLOWED_DOMAINS=yourdomain.com,yoursite.org
```

### 4. Customize Timeouts

```env
WELCOME_DELETE_TIMEOUT=60  # Delete welcome after 60 seconds
ANTI_SPAM_TIME_WINDOW=15   # Check for spam every 15 seconds
```

---

## Support

### Get Help
- **Telegram**: [@bhosadu](https://t.me/bhosadu)
- **GitHub Issues**: Report bugs
- **Documentation**: Full guides in README.md

### Community
- Share your bot setup
- Report bugs
- Suggest features
- Contribute code

---

## What's Next?

After your bot is running:

1. ✅ **Configure welcome messages**
2. ✅ **Enable group protection**
3. ✅ **Set up moderation rules**
4. ✅ **Add bot to your groups**
5. ✅ **Customize settings per group**
6. ✅ **Invite friends to use it**

---

**That's it! You have a fully functional premium Telegram bot! 🎉**

Made with ❤️ by [@bhosadu](https://t.me/bhosadu)

---

## Quick Reference Card

```
📋 ESSENTIAL COMMANDS

Information:
/start   - Start the bot
/help    - Show all commands
/about   - Bot information

Admin (requires admin):
/kick @user [reason]
/ban @user [reason]
/mute @user <time> [reason]
/warn @user [reason]

Settings (requires admin):
/settings           - View settings
/setwelcome <msg>   - Set welcome
/setprefix <char>   - Set prefix
/protection <type>  - Toggle protection

Examples:
/setwelcome Welcome {member_name}!
/mute @spammer 1h Flooding
/protection spam
```

---

**Need help? → [@bhosadu](https://t.me/bhosadu)**
