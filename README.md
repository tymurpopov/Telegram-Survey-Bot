Telegram Survey Bot

A Telegram bot built with Aiogram that collects user responses through a questionnaire, stores them in a SQLite database, and exports the collected data to an Excel file.

Features
Multi-step questionnaire
SQLite database storage
Excel export
Admin-only commands
Simple setup
Built with Aiogram 3
Requirements
Python 3.10+
Telegram Bot Token
Installation

Clone the repository:

git clone https://github.com/TymurPopov/telegram-survey-bot.git
cd telegram-survey-bot

Create a virtual environment:

python -m venv .venv

Activate the virtual environment:

Windows
.venv\Scripts\activate
Linux / macOS
source .venv/bin/activate

Install dependencies:

pip install -r requirements.txt
Configuration
1. Create a .env file

Create a file named .env in the project root directory:

BOT_TOKEN=YOUR_BOT_TOKEN_HERE
2. Get a Telegram Bot Token
Open Telegram.
Search for @BotFather.
Send /newbot.
Follow the instructions.
Copy the bot token.
Paste it into your .env file.

Example:

BOT_TOKEN=1234567890:AAExampleTokenHere
3. Get Your Telegram User ID

Admin commands require your Telegram User ID.

Method 1:

Search for @userinfobot in Telegram.
Press Start.
Copy the value labeled Id.

Method 2:

Search for @myidbot.
Press Start.
Copy your ID.

Example:

123456789
4. Configure Admin Access

Open config.py and replace:

ADMIN_ID = 123456789

with your Telegram User ID:

ADMIN_ID = YOUR_TELEGRAM_ID

Only this user will be able to use admin commands.

Run the Bot
python telegram_bot.py
Commands
User Commands
/start

Starts the questionnaire.

Admin Commands
/export

Exports all collected responses to an Excel file.

/clear

Clears all stored responses from the database.

Project Structure
telegram-survey-bot/
│
├── telegram_bot.py
├── database.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
└── .env
Security Notes

Never upload the following files to GitHub:

.env
*.db
*.xlsx

The .gitignore file is already configured to exclude them.

License

This project is available under the MIT License.
