# Telegram Bot Homework Tasks

This repository contains a set of homework tasks for learning and practicing building Telegram bots using the `python-telegram-bot` (v13.15) library. Each task focuses on a specific feature or functionality of Telegram bots.

## Prerequisites
- Python 3.8+
- A Telegram Bot Token (obtained from [@BotFather](https://t.me/BotFather))

## Setup Instructions

1. **Clone the repository:**
   Navigate to the directory where you want to clone this project.

2. **Create a virtual environment and activate it:**
   ```bash
   python3.10 -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```

3. **Install the required dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up Environment Variables:**
   Copy the `.env.sample` file to `.env`:
   ```bash
   cp .env.sample .env
   ```
   Open the newly created `.env` file and replace the placeholder with your actual bot token:
   ```env
   BOT_TOKEN=your_bot_token_here
   ```

## Tasks Overview

Here is a brief description of the homework tasks included in this repository:

### Task 1: Echo Bot (`task1_echo.py`)
A simple bot that echoes back any text message it receives. This task demonstrates the basic structure of a Telegram bot, setting up the dispatcher, and basic message handlers.

### Task 2: Media Counter (`task2_media_counter.py`)
A bot designed to handle and process different types of media (photos, videos, documents, etc.) sent by users, and it tracks or counts the media messages.

### Task 3: Smart Processor (`task3_smart_processor.py`)
A bot that intelligently processes text. It may include features like text manipulation, filtering, or extracting specific information from user text inputs based on defined rules.

### Task 4: File Manager (`task4_file_manager.py`)
A bot that handles file uploads and interactions, providing basic file management capabilities such as saving user files and returning them.

### Task 5: Quiz Bot (`task5_quiz_bot.py`)
An interactive quiz bot that uses Telegram's features to ask questions, track answers, and score users.

## Testing
The repository includes unit tests to ensure the functionality and reliability of the bot handlers. Tests are written using `pytest` and `pytest-mock`.

To run the tests, simply execute the following command in the root directory:
```bash
pytest tests/
```
