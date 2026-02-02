# 🚀 Deployment Guide

Complete deployment instructions for Premium Telegram Bot.

---

## Table of Contents

1. [Railway Deployment](#railway-deployment)
2. [Docker Deployment](#docker-deployment)
3. [VPS Deployment](#vps-deployment)
4. [Heroku Deployment](#heroku-deployment)
5. [Environment Variables](#environment-variables)
6. [Troubleshooting](#troubleshooting)

---

## Railway Deployment

### Prerequisites
- GitHub account
- Railway account (free tier available)
- Telegram bot token from [@BotFather](https://t.me/BotFather)

### Step-by-Step Guide

#### 1. Prepare Repository

```bash
# Fork or clone this repository
git clone <repo-url>
cd premium-telegram-bot
```

#### 2. Create Railway Project

1. Go to [railway.app](https://railway.app)
2. Sign in with GitHub
3. Click **"New Project"**
4. Select **"Deploy from GitHub repo"**
5. Choose your repository

#### 3. Add Database

1. Click **"New"** in your project
2. Select **"Database"** → **"PostgreSQL"**
3. Railway automatically sets `DATABASE_URL`

#### 4. Add Redis (Optional)

1. Click **"New"** → **"Database"** → **"Redis"**
2. Railway automatically sets `REDIS_URL`

#### 5. Configure Environment Variables

In your bot service, click **"Variables"** and add:

**Required:**
```env
TELEGRAM_BOT_TOKEN=your_bot_token_here
TELEGRAM_ADMIN_IDS=your_telegram_user_id
```

**Optional:**
```env
SPOTIFY_CLIENT_ID=your_spotify_id
SPOTIFY_CLIENT_SECRET=your_spotify_secret
YOUTUBE_API_KEY=your_youtube_key
```

#### 6. Deploy

Railway automatically deploys your bot. Check logs to verify:

```
✅ Database initialized successfully
✅ Bot initialized successfully
✅ Bot is now running...
```

#### 7. Get Your User ID

1. Message [@userinfobot](https://t.me/userinfobot) on Telegram
2. Copy your user ID
3. Add it to `TELEGRAM_ADMIN_IDS` in Railway

#### 8. Test Your Bot

1. Find your bot on Telegram
2. Send `/start`
3. You should receive a welcome message

### Railway Tips

- **Logs**: Click on your service → "Deployments" → View logs
- **Restart**: Settings → "Restart"
- **Custom Domain**: Settings → "Domains"
- **Environment**: Variables are live-reloaded

---

## Docker Deployment

### Local Development

#### 1. Install Docker

- **Linux**: `curl -fsSL https://get.docker.com | sh`
- **Mac/Windows**: Download Docker Desktop

#### 2. Configure Environment

```bash
cp .env.example .env
nano .env  # Add your configuration
```

#### 3. Start Services

```bash
# Build and start
docker-compose up -d

# View logs
docker-compose logs -f bot

# Stop services
docker-compose down
```

### Production Docker

#### 1. Build Image

```bash
docker build -t premium-telegram-bot .
```

#### 2. Run Container

```bash
docker run -d \
  --name telegram-bot \
  --restart unless-stopped \
  --env-file .env \
  -v $(pwd)/logs:/app/logs \
  premium-telegram-bot
```

#### 3. View Logs

```bash
docker logs -f telegram-bot
```

#### 4. Update Bot

```bash
# Pull latest code
git pull

# Rebuild and restart
docker-compose up -d --build
```

---

## VPS Deployment

### Prerequisites
- Ubuntu 20.04+ or Debian 11+
- Root or sudo access
- Domain (optional)

### Step-by-Step Installation

#### 1. Update System

```bash
sudo apt update && sudo apt upgrade -y
```

#### 2. Install Python

```bash
sudo apt install python3.11 python3.11-venv python3-pip -y
```

#### 3. Install PostgreSQL

```bash
sudo apt install postgresql postgresql-contrib -y
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

#### 4. Create Database

```bash
sudo -u postgres psql
```

```sql
CREATE DATABASE telegram_bot;
CREATE USER botuser WITH PASSWORD 'strong_password';
GRANT ALL PRIVILEGES ON DATABASE telegram_bot TO botuser;
\q
```

#### 5. Install Redis

```bash
sudo apt install redis-server -y
sudo systemctl start redis
sudo systemctl enable redis
```

#### 6. Clone Repository

```bash
cd /opt
sudo git clone <repo-url> premium-telegram-bot
cd premium-telegram-bot
```

#### 7. Setup Environment

```bash
sudo python3 -m venv venv
sudo ./venv/bin/pip install -r requirements.txt
```

#### 8. Configure Bot

```bash
sudo cp .env.example .env
sudo nano .env
```

Add:
```env
TELEGRAM_BOT_TOKEN=your_token
DATABASE_URL=postgresql://botuser:strong_password@localhost/telegram_bot
REDIS_URL=redis://localhost:6379
```

#### 9. Create Systemd Service

```bash
sudo nano /etc/systemd/system/telegram-bot.service
```

```ini
[Unit]
Description=Premium Telegram Bot
After=network.target postgresql.service redis.service

[Service]
Type=simple
User=root
WorkingDirectory=/opt/premium-telegram-bot
Environment="PATH=/opt/premium-telegram-bot/venv/bin"
ExecStart=/opt/premium-telegram-bot/venv/bin/python main.py
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

#### 10. Start Service

```bash
sudo systemctl daemon-reload
sudo systemctl start telegram-bot
sudo systemctl enable telegram-bot
sudo systemctl status telegram-bot
```

#### 11. View Logs

```bash
sudo journalctl -u telegram-bot -f
```

### VPS Maintenance

#### Update Bot

```bash
cd /opt/premium-telegram-bot
sudo git pull
sudo ./venv/bin/pip install -r requirements.txt
sudo systemctl restart telegram-bot
```

#### Backup Database

```bash
sudo -u postgres pg_dump telegram_bot > backup_$(date +%Y%m%d).sql
```

#### Restore Database

```bash
sudo -u postgres psql telegram_bot < backup_20240202.sql
```

---

## Heroku Deployment

### Prerequisites
- Heroku account
- Heroku CLI installed

### Deployment Steps

#### 1. Login to Heroku

```bash
heroku login
```

#### 2. Create App

```bash
heroku create your-bot-name
```

#### 3. Add Buildpack

```bash
heroku buildpacks:set heroku/python
```

#### 4. Add PostgreSQL

```bash
heroku addons:create heroku-postgresql:mini
```

#### 5. Add Redis

```bash
heroku addons:create heroku-redis:mini
```

#### 6. Set Environment Variables

```bash
heroku config:set TELEGRAM_BOT_TOKEN=your_token
heroku config:set TELEGRAM_ADMIN_IDS=your_id
```

#### 7. Deploy

```bash
git push heroku main
```

#### 8. Scale Dyno

```bash
heroku ps:scale web=0 worker=1
```

#### 9. View Logs

```bash
heroku logs --tail
```

---

## Environment Variables

### Required Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `TELEGRAM_BOT_TOKEN` | Bot token from @BotFather | `123456:ABC-DEF1234...` |
| `TELEGRAM_ADMIN_IDS` | Admin user IDs (comma-separated) | `123456789,987654321` |

### Optional Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | `sqlite:///bot.db` |
| `REDIS_URL` | Redis connection string | In-memory cache |
| `SPOTIFY_CLIENT_ID` | Spotify API client ID | Disabled |
| `SPOTIFY_CLIENT_SECRET` | Spotify API secret | Disabled |
| `YOUTUBE_API_KEY` | YouTube API key | Disabled |
| `LOG_LEVEL` | Logging level | `INFO` |
| `ANTI_SPAM_ENABLED` | Enable anti-spam | `true` |
| `ANTI_LINK_ENABLED` | Enable anti-link | `true` |

See `.env.example` for complete list.

---

## Troubleshooting

### Bot Not Starting

**Problem**: Bot crashes on startup

**Solutions**:
1. Check `TELEGRAM_BOT_TOKEN` is correct
2. Verify all required dependencies installed
3. Check logs for specific error
4. Ensure database is accessible

```bash
# Test database connection
python -c "from db.migrations import check_db_connection; check_db_connection()"
```

### Database Connection Errors

**Problem**: Cannot connect to PostgreSQL

**Solutions**:
1. Verify `DATABASE_URL` format
2. Check database is running
3. Verify credentials
4. Check firewall rules

```bash
# Test PostgreSQL
psql $DATABASE_URL -c "SELECT 1"
```

### Commands Not Working

**Problem**: Bot doesn't respond to commands

**Solutions**:
1. Check bot is admin in group
2. Verify command prefix with `/settings`
3. Check logs for errors
4. Ensure bot has necessary permissions

### High Memory Usage

**Problem**: Bot using too much memory

**Solutions**:
1. Reduce `MAX_CONNECTIONS` in .env
2. Enable Redis caching
3. Clear old logs
4. Restart bot periodically

### Rate Limiting

**Problem**: Telegram rate limits

**Solutions**:
1. Reduce message frequency
2. Implement proper delays
3. Use message queuing
4. Contact [@bhosadu](https://t.me/bhosadu) for help

---

## Performance Optimization

### 1. Enable Redis Caching

```env
REDIS_URL=redis://localhost:6379
```

### 2. Configure Connection Pool

```env
MAX_CONNECTIONS=20
```

### 3. Enable Database Indexing

Indexes are automatically created on startup.

### 4. Monitor Logs

```bash
# Railway
railway logs

# Docker
docker logs -f telegram-bot

# Systemd
journalctl -u telegram-bot -f
```

---

## Security Best Practices

1. **Never commit .env file**
2. **Use strong database passwords**
3. **Restrict admin IDs**
4. **Enable HTTPS for webhooks** (if using)
5. **Keep dependencies updated**
6. **Monitor logs for suspicious activity**
7. **Backup database regularly**

---

## Getting Help

- **Telegram**: [@bhosadu](https://t.me/bhosadu)
- **Issues**: GitHub Issues
- **Logs**: Check application logs first
- **Documentation**: README.md and code comments

---

**Created by [@bhosadu](https://t.me/bhosadu) with ❤️**
