import pytest
from utils.formatters import format_duration, format_number, truncate_text
from utils.validators import validate_duration, validate_url, validate_user_id


def test_format_duration():
    assert format_duration(0) == "0:00"
    assert format_duration(60) == "1:00"
    assert format_duration(3661) == "1:01:01"
    assert format_duration(125) == "2:05"


def test_format_number():
    assert format_number(500) == "500"
    assert format_number(1500) == "1.5K"
    assert format_number(1500000) == "1.5M"
    assert format_number(999) == "999"


def test_truncate_text():
    text = "This is a very long text that needs to be truncated"
    assert len(truncate_text(text, 20)) <= 20
    assert truncate_text("short", 20) == "short"


def test_validate_duration():
    assert validate_duration("5m") == 300
    assert validate_duration("1h") == 3600
    assert validate_duration("1d") == 86400
    assert validate_duration("invalid") is None


def test_validate_url():
    assert validate_url("https://google.com") is True
    assert validate_url("http://example.org") is True
    assert validate_url("not-a-url") is False


def test_validate_user_id():
    assert validate_user_id("123456") == 123456
    assert validate_user_id("invalid") is None
    assert validate_user_id("-1") is None
