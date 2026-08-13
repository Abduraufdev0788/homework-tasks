import pytest
from unittest.mock import MagicMock
import task5_quiz_bot as task5

def create_mock_update(user_id=123, text=None, has_photo=False, has_sticker=False):
    update = MagicMock()
    update.message.from_user.id = user_id
    update.message.chat.id = 1234567
    update.message.text = text
    update.message.photo = ["mock_photo"] if has_photo else []
    update.message.sticker = "mock_sticker" if has_sticker else None
    return update

@pytest.fixture(autouse=True)
def reset_state():
    """Reset the global quiz_states dictionary before each test."""
    task5.quiz_states = {}

def test_start_quiz_handler():
    update = create_mock_update(text="start quiz")
    context = MagicMock()
    
    task5.start_quiz_handler(update, context)
    
    # State should be initialized
    assert 123 in task5.quiz_states
    assert task5.quiz_states[123]['current_question_index'] == 0
    assert task5.quiz_states[123]['score'] == 0
    
    # First question should be asked
    reply = context.bot.send_message.call_args[1]['text']
    assert "What is the capital of France?" in reply

def test_answer_handler_correct():
    # Setup state
    task5.quiz_states[123] = {'current_question_index': 0, 'score': 0}
    
    # Correct answer for Q1 is 'B'
    update = create_mock_update(text="B")
    context = MagicMock()
    
    task5.answer_handler(update, context)
    
    # Score should increase
    assert task5.quiz_states[123]['score'] == 1
    # Should move to next question
    assert task5.quiz_states[123]['current_question_index'] == 1

def test_distraction_handler():
    # Setup state
    task5.quiz_states[123] = {'current_question_index': 0, 'score': 0}
    
    update = create_mock_update(has_photo=True)
    context = MagicMock()
    
    task5.distraction_handler(update, context)
    context.bot.send_message.assert_called_once_with(
        chat_id=update.message.chat.id,
        text="Please focus on the quiz!"
    )

def test_unrelated_text_handler():
    # Setup state
    task5.quiz_states[123] = {'current_question_index': 0, 'score': 0}
    
    update = create_mock_update(text="Hello bot")
    context = MagicMock()
    
    task5.unrelated_text_handler(update, context)
    context.bot.send_message.assert_called_once_with(
        chat_id=update.message.chat.id,
        text="Please answer with A, B, C, or D."
    )

def test_reset_command_handler():
    # Setup state
    task5.quiz_states[123] = {'current_question_index': 2, 'score': 1}
    
    update = create_mock_update()
    context = MagicMock()
    
    task5.reset_command_handler(update, context)
    
    assert 123 not in task5.quiz_states
    context.bot.send_message.assert_called_once_with(
        chat_id=update.message.chat.id,
        text="Quiz has been reset."
    )
