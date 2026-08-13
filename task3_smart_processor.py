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
    text = update.message.text
    text = text[6:]
    context.bot.send_message(
        chat_id=update.message.chat.id,
        text=text.upper()
    )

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
    text = update.message.text
    text = text[6:]
    context.bot.send_message(
        chat_id=update.message.chat.id,
        text=text.lower()
    )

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
    text = update.message.text 
    text = text[6:]
    text = text.split(" ")

    count_text = len(text)

    context.bot.send_message(
        chat_id=update.message.chat.id,
        text=f"Word count: {count_text}"
    )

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
    text = update.message.text[8:]
    context.bot.send_message(
        chat_id=update.message.chat.id,
        text=text[::-1]
    )

def fallback_handler(update, context):
    """
    Handle any other text messages.
    
    Args:
        update: The update object.
        context: The context object.
        
    TODO:
        - Send a help message explaining the available commands: UPPER:, LOWER:, COUNT:, REVERSE:
    """
    context.bot.send_message(
        chat_id=update.message.chat.id,
        text="Commands: UPPER:, LOWER:, COUNT:, REVERSE:"
    )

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
    updater = Updater(token=BOT_TOKEN)
    dispatcher = updater.dispatcher

    dispatcher.add_handler(MessageHandler(Filters.text, fallback_handler))
    dispatcher.add_handler(MessageHandler(Filters.regex(r"^UPPER:"), upper_handler))
    dispatcher.add_handler(MessageHandler(Filters.regex(r"^LOWER:"), lower_handler))
    dispatcher.add_handler(MessageHandler(Filters.regex(r"^COUNT:"), count_handler))
    dispatcher.add_handler(MessageHandler(Filters.regex(r"^REVERSE:"), reverse_handler))


    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()
