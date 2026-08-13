import os
from dotenv import load_dotenv
from telegram.ext import Updater, MessageHandler, Filters

load_dotenv()
BOT_TOKEN = os.getenv("TOKEN")

def document_handler(update, context):
    """
    Handle document file uploads (.pdf, .txt, .doc, etc.).
    
    Args:
        update: The update object.
        context: The context object.
        
    TODO:
        - Retrieve the document object from the update.
        - Extract its file_name and file_size.
        - Send a formatted message back with these details.
    """
    pass


def audio_handler(update, context):
    """
    Handle audio file uploads.
    
    Args:
        update: The update object.
        context: The context object.
        
    TODO:
        - Retrieve the audio object from the update.
        - Extract its duration (and other metadata if available).
        - Send a formatted message back with these details.
    """
    pass
    

def video_handler(update, context):
    """
    Handle video file uploads.
    
    Args:
        update: The update object.
        context: The context object.
        
    TODO:
        - Retrieve the video object from the update.
        - Reply with: "Video received! Please wait for processing..."
        - Send back the video file_id in a subsequent message.
    """
    pass    

    

def invalid_file_handler(update, context):
    """
    Reject all other file/media types.
    
    Args:
        update: The update object.
        context: The context object.
        
    TODO:
        - Respond with an appropriate message explaining that this file type is not supported.
    """
    pass


def main():
    """
    Main function to start the bot.
    
    TODO:
        1. Initialize the Updater with your BOT_TOKEN.
        2. Get the dispatcher.
        3. Register handlers using Filters.document, Filters.audio, and Filters.video.
        4. Register a fallback handler for unsupported files (e.g., animations, voice notes).
        5. Start polling and keep the bot running.
    """
    pass    


if __name__ == '__main__':
    main()
