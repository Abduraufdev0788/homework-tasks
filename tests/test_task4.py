import pytest
from unittest.mock import MagicMock
from task4_file_manager import document_handler, audio_handler, video_handler, invalid_file_handler

def create_mock_update():
    update = MagicMock()
    update.message.chat.id = 1234567
    return update

def test_document_handler():
    update = create_mock_update()
    update.message.document.file_name = "test.pdf"
    update.message.document.file_size = 1024
    context = MagicMock()
    
    document_handler(update, context)
    
    reply = context.bot.send_message.call_args[1]['text']
    assert "test.pdf" in reply
    assert "1024" in str(reply)

def test_audio_handler():
    update = create_mock_update()
    update.message.audio.duration = 120
    context = MagicMock()
    
    audio_handler(update, context)
    
    reply = context.bot.send_message.call_args[1]['text']
    assert "120" in str(reply)

def test_video_handler():
    update = create_mock_update()
    update.message.video.file_id = "video_file_123"
    context = MagicMock()
    
    video_handler(update, context)
    
    # Should reply with "Video received! Please wait..."
    context.bot.send_message.assert_called_with(
        chat_id=update.message.chat.id,
        text="Video received! Please wait for processing..."
    )
    # Should send the video file_id back
    context.bot.send_video.assert_called_with(
        chat_id=update.message.chat.id,
        video="video_file_123"
    )
