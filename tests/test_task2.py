import pytest
from unittest.mock import MagicMock
import task2_media_counter as task2

def create_mock_update(user_id=123, has_photo=False, has_sticker=False):
    update = MagicMock()
    update.message.from_user.id = user_id
    update.message.chat.id = 1234567
    update.message.photo = ["mock_photo_obj"] if has_photo else []
    update.message.sticker = "mock_sticker_obj" if has_sticker else None
    return update

@pytest.fixture(autouse=True)
def reset_stats():
    """Reset the global user_stats dictionary before each test."""
    task2.user_stats = {}

def test_photo_handler():
    update = create_mock_update(user_id=1, has_photo=True)
    context = MagicMock()
    
    # First photo
    task2.photo_handler(update, context)
    context.bot.send_message.assert_called_with(
        chat_id=update.message.chat.id,
        text="Photo received! Total photos: 1"
    )
    
    # Second photo
    task2.photo_handler(update, context)
    context.bot.send_message.assert_called_with(
        chat_id=update.message.chat.id,
        text="Photo received! Total photos: 2"
    )
    
    assert task2.user_stats[1]['photos'] == 2

def test_sticker_handler():
    update = create_mock_update(user_id=2, has_sticker=True)
    context = MagicMock()
    
    task2.sticker_handler(update, context)
    context.bot.send_message.assert_called_with(
        chat_id=update.message.chat.id,
        text="Nice sticker! Total stickers: 1"
    )
    
    assert task2.user_stats[2]['stickers'] == 1

def test_stats_command_handler():
    # Setup some dummy data
    task2.user_stats[100] = {'photos': 5, 'stickers': 3}
    
    update = create_mock_update(user_id=100)
    context = MagicMock()
    
    task2.stats_command_handler(update, context)
    
    # Check that the reply contains the correct counts
    reply_kwargs = context.bot.send_message.call_args[1]
    assert "5" in reply_kwargs['text'] and "3" in reply_kwargs['text']
