import os
from dotenv import load_dotenv

load_dotenv()

# Bot Token
DISCORD_TOKEN = os.getenv('DISCORD_TOKEN')

# Kanal IDs wo die Werbung gesendet werden soll
ADVERTISEMENT_CHANNEL_ID = int(os.getenv('ADVERTISEMENT_CHANNEL_ID', '0'))

# Zeitintervall in Stunden (Standard: 6 Stunden)
ADVERTISEMENT_INTERVAL_HOURS = int(os.getenv('ADVERTISEMENT_INTERVAL_HOURS', '6'))

# Bot Prefix (optional)
BOT_PREFIX = os.getenv('BOT_PREFIX', '!')
