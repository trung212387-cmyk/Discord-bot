import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"Đăng nhập: {bot.user}")

@bot.command()
async def ping(ctx):
    await ctx.send("Pong!")

bot.run("MTUyMzIzNDAwNTEwMzgwNDQ3Ng.G1gDxz.beQDPPR4YY6xHSs7bdzE5U3cOOUlzDw0yUwMZ8")