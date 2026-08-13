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

    user_id = update.message.from_user.id
    stats = user_stats.setdefault(user_id, {"photos": 0, "stickers": 0})
    stats["photos"] += 1
    context.bot.send_message(
        chat_id=update.message.chat.id,
        text=f"Photo received! Total photos: {stats['photos']}"
    )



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
    user_id = update.message.from_user.id
    stats = user_stats.setdefault(user_id, {"photos": 0, "stickers": 0})
    stats["stickers"] += 1
    context.bot.send_message(
        chat_id=update.message.chat.id,
        text=f"Nice sticker! Total stickers: {stats['stickers']}"
    )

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
    user_id = update.message.from_user.id
    stats = user_stats.get(user_id, {"photos": 0, "stickers": 0})
    context.bot.send_message(
        chat_id=update.message.chat.id,
        text=f"Photos: {stats['photos']}\nStickers: {stats['stickers']}"
    )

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
    updater = Updater(token=BOT_TOKEN)
    dispatcher = updater.dispatcher

    dispatcher.add_handler(CommandHandler("stats", stats_command_handler))
    dispatcher.add_handler(MessageHandler(Filters.photo, photo_handler))
    dispatcher.add_handler(MessageHandler(Filters.sticker, sticker_handler))
    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()
