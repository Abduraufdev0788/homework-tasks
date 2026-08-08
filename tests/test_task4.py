import pytest
from unittest.mock import MagicMock
from task4_file_manager import document_handler, audio_handler, video_handler, invalid_file_handler

def create_mock_update():
    update = MagicMock()
    return update

def test_document_handler():
    update = create_mock_update()
    update.message.document.file_name = "test.pdf"
    update.message.document.file_size = 1024
    context = MagicMock()
    
    document_handler(update, context)
    
    reply = update.message.reply_text.call_args[0][0]
    assert "test.pdf" in reply
    assert "1024" in str(reply)

def test_audio_handler():
    update = create_mock_update()
    update.message.audio.duration = 120
    context = MagicMock()
    
    audio_handler(update, context)
    
    reply = update.message.reply_text.call_args[0][0]
    assert "120" in str(reply)

def test_video_handler():
    update = create_mock_update()
    update.message.video.file_id = "video_file_123"
    context = MagicMock()
    
    video_handler(update, context)
    
    # Should reply with "Video received! Please wait..."
    update.message.reply_text.assert_called_with("Video received! Please wait for processing...")
    # Should send the video file_id back
    update.message.reply_video.assert_called_with(video="video_file_123")
