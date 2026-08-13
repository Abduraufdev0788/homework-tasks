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
    text = update.message.text

    if "hello" in text.lower():
        context.bot.send_message(
            chat_id = update.message.chat.id,
            text = "Hello! How can I help you today?",
        ) 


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
    text = update.message.text
    
    if "bye" in text.lower():
        context.bot.send_message(
            chat_id = update.message.chat.id,
            text = "Goodbye! Have a great day!",
        ) 

def echo_handler(update, context):

    context.bot.send_message(
        chat_id = update.message.chat.id,
        text = update.message.text,
    )   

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
    updater = Updater(token=BOT_TOKEN)
    dispatcher = updater.dispatcher


    dispatcher.add_handler(MessageHandler(Filters.text, echo_handler))
    dispatcher.add_handler(MessageHandler(Filters.regex("hello"), hello_handler))
    dispatcher.add_handler(MessageHandler(Filters.regex("bye"), bye_handler))


    updater.start_polling()
    updater.idle()
    

if __name__ == '__main__':
    main()
    


