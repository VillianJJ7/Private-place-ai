import discord
from discord.ext import commands
from discord import app_commands
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.guilds = True
intents.members = True
intents.messages = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} slash commands.")
    except Exception as e:
        print(e)

    print(f"{bot.user} is online!")

@bot.tree.command(name="createchannel", description="Create a new text channel")
@app_commands.checks.has_permissions(manage_channels=True)
async def createchannel(interaction: discord.Interaction, name: str):
    await interaction.guild.create_text_channel(name)
    await interaction.response.send_message(f"✅ Created channel **{name}**.", ephemeral=True)

@bot.tree.command(name="deletechannel", description="Delete the current channel")
@app_commands.checks.has_permissions(manage_channels=True)
async def deletechannel(interaction: discord.Interaction):
    channel = interaction.channel
    await interaction.response.send_message("🗑️ Deleting channel...", ephemeral=True)
    await channel.delete()

@bot.tree.command(name="renamechannel", description="Rename the current channel")
@app_commands.checks.has_permissions(manage_channels=True)
async def renamechannel(interaction: discord.Interaction, name: str):
    await interaction.channel.edit(name=name)
    await interaction.response.send_message(f"✏️ Channel renamed to **{name}**.", ephemeral=True)

bot.run(TOKEN)
