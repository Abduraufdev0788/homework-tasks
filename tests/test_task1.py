import pytest
from unittest.mock import MagicMock

# Import the student's handlers
from task1_echo import hello_handler, bye_handler, echo_handler

def create_mock_update(text):
    """Helper to create a mock update object with text."""
    update = MagicMock()
    update.message.text = text
    return update

def test_hello_handler():
    """Test if hello_handler responds correctly to 'hello'."""
    update = create_mock_update("Hello there")
    context = MagicMock()
    
    hello_handler(update, context)
    
    update.message.reply_text.assert_called_once_with("Hello! How can I help you today?")

def test_bye_handler():
    """Test if bye_handler responds correctly to 'bye'."""
    update = create_mock_update("bye for now")
    context = MagicMock()
    
    bye_handler(update, context)
    
    update.message.reply_text.assert_called_once_with("Goodbye! Have a great day!")

def test_echo_handler():
    """Test if echo_handler echoes back the exact same text."""
    text = "Just a random message"
    update = create_mock_update(text)
    context = MagicMock()
    
    echo_handler(update, context)
    
    update.message.reply_text.assert_called_once_with(text)
