import discord
from discord.ext import commands

WELCOME_CHANNEL_NAME = "👋・welcome"

class Events(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member):
        channel = discord.utils.get(member.guild.text_channels, name=WELCOME_CHANNEL_NAME)

        if channel:
            embed = discord.Embed(
                title="🎉 Welcome!",
                description=f"Welcome to **{member.guild.name}**, {member.mention}!\n\nBe sure to read the rules and enjoy your stay.",
                color=0x57F287
            )

            embed.set_thumbnail(url=member.display_avatar.url)

            await channel.send(embed=embed)

async def setup(bot):
    await bot.add_cog(Events(bot))
