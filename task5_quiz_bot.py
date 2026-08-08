import os
from dotenv import load_dotenv
from telegram.ext import Updater, MessageHandler, Filters, CommandHandler

load_dotenv()
BOT_TOKEN = os.getenv("TOKEN")

# Global dictionary to store quiz state for each user
# Example: { 'user_id': {'current_question_index': 0, 'score': 0} }
quiz_states = {}

# The list of quiz questions
QUESTIONS = [
    {
        "question": "1. What is the capital of France?\n(A) London (B) Paris (C) Berlin (D) Madrid",
        "answer": "B"
    },
    {
        "question": "2. Which planet is known as the Red Planet?\n(A) Venus (B) Mars (C) Jupiter (D) Saturn",
        "answer": "B"
    },
    {
        "question": "3. What is 5 + 7?\n(A) 10 (B) 11 (C) 12 (D) 13",
        "answer": "C"
    }
]

def start_quiz_handler(update, context):
    """
    Handle the 'start quiz' trigger text.
    
    Args:
        update: The update object.
        context: The context object.
        
    TODO:
        - Check if the user is already taking the quiz.
        - Initialize their state in `quiz_states` (current_question_index=0, score=0).
        - Send the first question from the QUESTIONS list.
    """
    pass

def answer_handler(update, context):
    """
    Handle user answers (A, B, C, or D).
    
    Args:
        update: The update object.
        context: The context object.
        
    TODO:
        - Retrieve the user's current quiz state.
        - Compare the text (converted to upper) with the correct answer for the current question.
        - Update their score if correct, and send a confirmation message.
        - Move to the next question, or display the final score if the quiz is finished.
        - Clean up the user's state when finished.
    """
    pass

def distraction_handler(update, context):
    """
    Handle photos and stickers during the quiz.
    
    Args:
        update: The update object.
        context: The context object.
        
    TODO:
        - Check if the user is currently taking the quiz.
        - If so, respond with: "Please focus on the quiz!"
    """
    pass

def unrelated_text_handler(update, context):
    """
    Handle unrelated text during the quiz (not 'start quiz' and not A, B, C, D).
    
    Args:
        update: The update object.
        context: The context object.
        
    TODO:
        - Check if the user is currently taking the quiz.
        - If they are, remind them to answer with A, B, C, or D.
    """
    pass

def reset_command_handler(update, context):
    """
    Handle the /reset command to restart the quiz.
    
    Args:
        update: The update object.
        context: The context object.
        
    TODO:
        - Reset the user's state in `quiz_states`.
        - Send a message indicating the quiz was reset.
    """
    pass

def main():
    """
    Main function to start the bot.
    
    TODO:
        1. Initialize the Updater with your BOT_TOKEN.
        2. Get the dispatcher.
        3. Register the appropriate handlers:
           - 'start quiz' (Filters.regex)
           - answers A/B/C/D (Filters.regex)
           - photos/stickers (Filters.photo | Filters.sticker)
           - fallback text (Filters.text)
           - /reset command (CommandHandler)
        4. Start polling and keep the bot running.
    """
    pass

if __name__ == '__main__':
    main()
