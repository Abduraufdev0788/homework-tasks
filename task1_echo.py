import os
from dotenv import load_dotenv
from telegram.ext import Updater, MessageHandler, Filters

load_dotenv()
BOT_TOKEN = os.getenv("TOKEN")

def hello_handler(update, context):
    """
    Handle text messages containing the word "hello" (case-insensitive).
    
    Args:
        update: The update object containing information about the message.
        context: The context object.
        
    TODO:
        - Check if the message contains "hello"
        - Respond with "Hello! How can I help you today?"
    """
    pass

def bye_handler(update, context):
    """
    Handle text messages containing the word "bye" (case-insensitive).
    
    Args:
        update: The update object containing information about the message.
        context: The context object.
        
    TODO:
        - Check if the message contains "bye"
        - Respond with "Goodbye! Have a great day!"
    """
    pass

def echo_handler(update, context):
    """
    Echo back any other text messages.
    
    Args:
        update: The update object containing information about the message.
        context: The context object.
        
    TODO:
        - Echo the user's message back to them.
    """
    pass

def main():
    """
    Main function to start the bot.
    
    TODO:
        1. Initialize the Updater with your BOT_TOKEN.
        2. Get the dispatcher.
        3. Register the appropriate handlers using MessageHandler and Filters.
           (Hint: Use Filters.regex() for detecting specific words and Filters.text for the fallback).
        4. Start polling using updater.start_polling().
        5. Keep the bot running using updater.idle().
    """
    pass

if __name__ == '__main__':
    main()
