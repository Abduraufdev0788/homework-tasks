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
    document = update.message.document
    if document:
        context.bot.send_message(
            chat_id=update.message.chat.id,
            text=f"file name : {document.file_name},\nfayl hajmi : {document.file_size}"
        )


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
    document = update.message.audio
    context.bot.send_message(
        chat_id=update.message.chat.id,
        text=f"file name : {document.file_name},\nfayl hajmi : {document.file_size},\ndavomiyligi : {document.duration}"
    )
    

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
    video = update.message.video
    context.bot.send_message(
        chat_id=update.message.chat.id,
        text="Video received! Please wait for processing..."
    )
    context.bot.send_video(
        chat_id=update.message.chat.id,
        video=video.file_id
    )

    

def invalid_file_handler(update, context):
    """
    Reject all other file/media types.
    
    Args:
        update: The update object.
        context: The context object.
        
    TODO:
        - Respond with an appropriate message explaining that this file type is not supported.
    """
    context.bot.send_message(
        chat_id=update.message.chat.id,
        text="Iltimos togri fayl yuboring"
    )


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
    updater = Updater(token=BOT_TOKEN)
    dispatcher = updater.dispatcher


    dispatcher.add_handler(MessageHandler(Filters.audio, audio_handler))
    dispatcher.add_handler(MessageHandler(Filters.video, video_handler))
    dispatcher.add_handler(MessageHandler(Filters.document, document_handler))

    updater.start_polling()
    updater.idle()


if __name__ == '__main__':
    main()
