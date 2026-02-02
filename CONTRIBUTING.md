# Contributing to Premium Telegram Bot

First off, thank you for considering contributing to Premium Telegram Bot! 🎉

## Code of Conduct

This project and everyone participating in it is governed by basic principles of respect and professionalism.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues. When creating a bug report, include:

- **Description**: Clear description of the issue
- **Steps to Reproduce**: Detailed steps to reproduce the behavior
- **Expected Behavior**: What you expected to happen
- **Actual Behavior**: What actually happened
- **Environment**: OS, Python version, deployment method
- **Logs**: Relevant error logs

### Suggesting Enhancements

Enhancement suggestions are welcome! Please include:

- **Use Case**: Describe the problem you're trying to solve
- **Proposed Solution**: How you think it should work
- **Alternatives**: Any alternative solutions you've considered

### Pull Requests

1. Fork the repo and create your branch from `main`
2. If you've added code that should be tested, add tests
3. Ensure the test suite passes
4. Make sure your code follows the existing style
5. Write a clear commit message

## Development Setup

### 1. Clone and Setup

```bash
git clone <your-fork>
cd premium-telegram-bot
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Environment Configuration

```bash
cp .env.example .env
# Edit .env with your test bot token
```

### 3. Run Tests

```bash
pytest tests/ -v
```

### 4. Code Quality

```bash
# Format code
black .

# Sort imports
isort .

# Type checking
mypy .
```

## Coding Standards

### Python Style Guide

- Follow PEP 8
- Use type hints
- Write docstrings for functions and classes
- Keep functions focused and small
- Use descriptive variable names

### Example:

```python
from typing import Optional

async def process_user_command(
    user_id: int,
    command: str,
    args: Optional[list] = None,
) -> bool:
    """
    Process a user command.
    
    Args:
        user_id: Telegram user ID
        command: Command name
        args: Optional command arguments
    
    Returns:
        True if command was processed successfully
    """
    # Implementation here
    pass
```

### Commit Messages

- Use present tense ("Add feature" not "Added feature")
- Use imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit first line to 72 characters
- Reference issues and pull requests

Examples:
```
Add user statistics tracking
Fix anti-spam rate limiting bug
Update welcome message formatting
```

## Project Structure

```
premium-gc-bot/
├── config/          # Configuration and settings
├── handlers/        # Command and event handlers
├── services/        # Business logic and external services
├── models/          # Database models
├── utils/           # Utility functions
├── db/              # Database migrations
└── tests/           # Test files
```

## Adding New Features

### 1. Handlers

Add new command handlers in `handlers/`:

```python
@rate_limit(max_calls=5, time_window=60)
@log_errors
async def my_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    # Implementation
    pass

def setup_my_handlers(application):
    application.add_handler(CommandHandler("mycommand", my_command))
```

### 2. Services

Add business logic in `services/`:

```python
class MyService:
    def __init__(self):
        self.logger = get_logger(__name__)
    
    def process_data(self, data: dict) -> dict:
        # Implementation
        pass

my_service = MyService()
```

### 3. Models

Add database models in `models/`:

```python
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class MyModel(Base):
    __tablename__ = "my_table"
    
    id = Column(Integer, primary_key=True)
    name = Column(String)
```

## Testing

### Write Tests

```python
# tests/test_my_feature.py
import pytest
from services.my_service import my_service

def test_process_data():
    result = my_service.process_data({"key": "value"})
    assert result["status"] == "success"

@pytest.mark.asyncio
async def test_my_command():
    # Test async command
    pass
```

### Run Tests

```bash
# All tests
pytest

# Specific file
pytest tests/test_my_feature.py

# With coverage
pytest --cov=. tests/
```

## Documentation

- Update README.md if you change functionality
- Add docstrings to new functions/classes
- Update .env.example if you add configuration options
- Add examples for new features

## Need Help?

- **Telegram**: Contact [@bhosadu](https://t.me/bhosadu)
- **Issues**: Open an issue on GitHub

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Attribution

Special thanks to [@bhosadu](https://t.me/bhosadu) for creating this project.
