import os
from dotenv import load_dotenv
from telegram.ext import Updater, MessageHandler, Filters, CommandHandler

load_dotenv()
BOT_TOKEN = os.getenv("TOKEN")

# Global dictionary to store counts. 
# Example format: { 'user_id_1': {'photos': 5, 'stickers': 2}, ... }
# Note: In a real bot, you'd use a database. We'll use memory for this homework.
user_stats = {}

def photo_handler(update, context):
    """
    Handle incoming photo messages.
    
    Args:
        update: The update object containing information about the message.
        context: The context object.
        
    TODO:
        - Identify the user who sent the photo.
        - Update their photo count in the `user_stats` dictionary.
        - Respond with: "Photo received! Total photos: X" (where X is the new count).
    """
    pass    



def sticker_handler(update, context):
    """
    Handle incoming sticker messages.
    
    Args:
        update: The update object containing information about the message.
        context: The context object.
        
    TODO:
        - Identify the user who sent the sticker.
        - Update their sticker count in the `user_stats` dictionary.
        - Respond with: "Nice sticker! Total stickers: X" (where X is the new count).
    """
    pass    

def stats_command_handler(update, context):
    """
    Handle the /stats command.
    
    Args:
        update: The update object containing information about the message.
        context: The context object.
        
    TODO:
        - Retrieve the user's statistics from the `user_stats` dictionary.
        - Send a message displaying their total photo and sticker counts.
        - Handle the case where the user has no recorded stats yet.
    """
    pass    

def main():
    """
    Main function to start the bot.
    
    TODO:
        1. Initialize the Updater with your BOT_TOKEN.
        2. Get the dispatcher.
        3. Register handlers for:
           - Photos (using Filters.photo)
           - Stickers (using Filters.sticker)
           - The /stats command (using CommandHandler)
        4. Start polling and keep the bot running.
    """
    pass
   

if __name__ == '__main__':
    main()
