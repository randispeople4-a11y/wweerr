#!/bin/bash

echo "=================================================="
echo "Premium Telegram Bot - Setup Script"
echo "Created by @bhosadu"
echo "=================================================="
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.11+ first."
    exit 1
fi

echo "✅ Python 3 found: $(python3 --version)"
echo ""

# Create .env file if it doesn't exist
if [ ! -f .env ]; then
    echo "📝 Creating .env file from template..."
    cp .env.example .env
    echo "✅ .env file created. Please edit it with your configuration."
    echo ""
    echo "⚠️  Required: TELEGRAM_BOT_TOKEN"
    echo "⚠️  Recommended: TELEGRAM_ADMIN_IDS"
    echo ""
else
    echo "✅ .env file already exists"
    echo ""
fi

# Install dependencies
echo "📦 Installing dependencies..."
pip install -r requirements.txt

if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed successfully"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo ""
echo "=================================================="
echo "✅ Setup complete!"
echo "=================================================="
echo ""
echo "Next steps:"
echo "1. Edit .env file with your bot token: nano .env"
echo "2. Run the bot: python main.py"
echo ""
echo "For Docker deployment:"
echo "  docker-compose up -d"
echo ""
echo "For Railway deployment:"
echo "  See README.md for instructions"
echo ""
echo "=================================================="
echo "Support: @bhosadu on Telegram"
echo "=================================================="
