import os
from dotenv import load_dotenv
from telegram.ext import Updater, MessageHandler, Filters

load_dotenv()
BOT_TOKEN = os.getenv("TOKEN")

def upper_handler(update, context):
    """
    Process text starting with 'UPPER:'.
    
    Args:
        update: The update object.
        context: The context object.
        
    TODO:
        - Extract the text after 'UPPER:'
        - Handle empty text edge case.
        - Convert the extracted text to uppercase and send it back.
    """
    pass

def lower_handler(update, context):
    """
    Process text starting with 'LOWER:'.
    
    Args:
        update: The update object.
        context: The context object.
        
    TODO:
        - Extract the text after 'LOWER:'
        - Handle empty text edge case.
        - Convert the extracted text to lowercase and send it back.
    """
    pass

def count_handler(update, context):
    """
    Process text starting with 'COUNT:'.
    
    Args:
        update: The update object.
        context: The context object.
        
    TODO:
        - Extract the text after 'COUNT:'
        - Handle empty text edge case.
        - Count the number of words in the text and send back "Word count: X".
    """
    pass

def reverse_handler(update, context):
    """
    Process text starting with 'REVERSE:'.
    
    Args:
        update: The update object.
        context: The context object.
        
    TODO:
        - Extract the text after 'REVERSE:'
        - Handle empty text edge case.
        - Reverse the extracted text and send it back.
    """
    pass

def fallback_handler(update, context):
    """
    Handle any other text messages.
    
    Args:
        update: The update object.
        context: The context object.
        
    TODO:
        - Send a help message explaining the available commands: UPPER:, LOWER:, COUNT:, REVERSE:
    """
    pass

def main():
    """
    Main function to start the bot.
    
    TODO:
        1. Initialize the Updater with your BOT_TOKEN.
        2. Get the dispatcher.
        3. Register handlers for the 4 text commands using Filters.regex().
        4. Register a fallback handler for any other text messages.
        5. Start polling and keep the bot running.
    """
    pass

if __name__ == '__main__':
    main()
