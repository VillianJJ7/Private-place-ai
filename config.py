import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

# Bot Settings
BOT_NAME = "Private Place"
BOT_VERSION = "1.0.0"

# Embed Colors
SUCCESS_COLOR = 0x57F287
ERROR_COLOR = 0xED4245
INFO_COLOR = 0x5865F2
