import discord
from discord.ext import commands
from discord import app_commands

class Channels(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @app_commands.command(name="lock", description="Lock the current channel")
    @app_commands.checks.has_permissions(manage_channels=True)
    async def lock(self, interaction: discord.Interaction):
        overwrite = interaction.channel.overwrites_for(interaction.guild.default_role)
        overwrite.send_messages = False
        await interaction.channel.set_permissions(interaction.guild.default_role, overwrite=overwrite)
        await interaction.response.send_message("🔒 Channel locked.")

    @app_commands.command(name="unlock", description="Unlock the current channel")
    @app_commands.checks.has_permissions(manage_channels=True)
    async def unlock(self, interaction: discord.Interaction):
        overwrite = interaction.channel.overwrites_for(interaction.guild.default_role)
        overwrite.send_messages = True
        await interaction.channel.set_permissions(interaction.guild.default_role, overwrite=overwrite)
        await interaction.response.send_message("🔓 Channel unlocked.")

    @app_commands.command(name="createcategory", description="Create a category")
    @app_commands.checks.has_permissions(manage_channels=True)
    async def createcategory(self, interaction: discord.Interaction, name: str):
        await interaction.guild.create_category(name)
        await interaction.response.send_message(f"✅ Created category **{name}**.")

    @app_commands.command(name="createvoice", description="Create a voice channel")
    @app_commands.checks.has_permissions(manage_channels=True)
    async def createvoice(self, interaction: discord.Interaction, name: str):
        await interaction.guild.create_voice_channel(name)
        await interaction.response.send_message(f"🎤 Created voice channel **{name}**.")

async def setup(bot):
    await bot.add_cog(Channels(bot))
