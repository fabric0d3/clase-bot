import discord
from discord.ext import commands
import random
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.command()
async def fabri(ctx):
    await ctx.send(f"me gusta jugar videojuegos 😄")




@bot.event
async def on_ready():
    print(f'We have logged in as {bot.user}')

@bot.command()
async def hello(ctx):
    await ctx.send(f'Hola, soy un bot {bot.user}!')

@bot.command()
async def heh(ctx, count_heh = 20):
    await ctx.send("heh" * count_heh)

@bot.command()
async def python(ctx):
    await ctx.send("python es el mejor lenguaje de todos")

@bot.command()
async def moneda(ctx):
    resultado = random.choice(["Cara 😀", "Sello 🪙"])
    await ctx.send(resultado)


