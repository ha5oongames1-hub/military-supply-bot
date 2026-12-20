import discord
from discord.ext import commands
import os

TOKEN = os.getenv("BOT_TOKEN")

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Bot Online: {bot.user}")

@bot.command()
@commands.has_permissions(manage_messages=True)
async def test(ctx):
    await ctx.send("✅ نظام الإمداد العسكري يعمل!")

@bot.command()
async def panel(ctx):
    await ctx.send(
        "📦 **MILITARY SUPPLY CENTER**\n"
        "نظام استقبال طلبات الإمداد العسكري جاهز."
    )

bot.run(TOKEN)
