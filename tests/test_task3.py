import pytest
from unittest.mock import MagicMock
from task3_smart_processor import upper_handler, lower_handler, count_handler, reverse_handler, fallback_handler

def create_mock_update(text):
    update = MagicMock()
    update.message.text = text
    return update

def test_upper_handler():
    update = create_mock_update("UPPER:hello world")
    context = MagicMock()
    upper_handler(update, context)
    update.message.reply_text.assert_called_once_with("HELLO WORLD")

def test_lower_handler():
    update = create_mock_update("LOWER:HELLO WORLD")
    context = MagicMock()
    lower_handler(update, context)
    update.message.reply_text.assert_called_once_with("hello world")

def test_count_handler():
    update = create_mock_update("COUNT:The quick brown fox")
    context = MagicMock()
    count_handler(update, context)
    update.message.reply_text.assert_called_once_with("Word count: 4")

def test_reverse_handler():
    update = create_mock_update("REVERSE:Python")
    context = MagicMock()
    reverse_handler(update, context)
    update.message.reply_text.assert_called_once_with("nohtyP")

def test_fallback_handler():
    update = create_mock_update("Just some random text")
    context = MagicMock()
    fallback_handler(update, context)
    
    reply = update.message.reply_text.call_args[0][0]
    assert "UPPER:" in reply or "COUNT:" in reply  # Check if help message mentions commands
