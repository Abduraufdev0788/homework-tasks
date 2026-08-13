import pytest
from unittest.mock import MagicMock
from task3_smart_processor import upper_handler, lower_handler, count_handler, reverse_handler, fallback_handler

def create_mock_update(text):
    update = MagicMock()
    update.message.text = text
    update.message.chat.id = 1234567
    return update

def test_upper_handler():
    update = create_mock_update("UPPER:hello world")
    context = MagicMock()
    upper_handler(update, context)
    context.bot.send_message.assert_called_once_with(
        chat_id=update.message.chat.id,
        text="HELLO WORLD"
    )

def test_lower_handler():
    update = create_mock_update("LOWER:HELLO WORLD")
    context = MagicMock()
    lower_handler(update, context)
    context.bot.send_message.assert_called_once_with(
        chat_id=update.message.chat.id,
        text="hello world"
    )

def test_count_handler():
    update = create_mock_update("COUNT:The quick brown fox")
    context = MagicMock()
    count_handler(update, context)
    context.bot.send_message.assert_called_once_with(
        chat_id=update.message.chat.id,
        text="Word count: 4"
    )

def test_reverse_handler():
    update = create_mock_update("REVERSE:Python")
    context = MagicMock()
    reverse_handler(update, context)
    context.bot.send_message.assert_called_once_with(
        chat_id=update.message.chat.id,
        text="nohtyP"
    )

def test_fallback_handler():
    update = create_mock_update("Just some random text")
    context = MagicMock()
    fallback_handler(update, context)
    
    reply = context.bot.send_message.call_args[1]['text']
    assert "UPPER:" in reply or "COUNT:" in reply  # Check if help message mentions commands
