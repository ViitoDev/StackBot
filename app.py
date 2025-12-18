import discord
from discord.ext import commands

# Configura as permissões (Intents)
intents = discord.Intents.default()
intents.message_content = True  # Permite ler o conteúdo das mensagens

# Define o prefixo dos comandos
bot = commands.Bot(command_prefix='^', intents=intents)

@bot.event
async def on_ready():
    print(f'Bot logado como {bot.user.name} (ID: {bot.user.id})')
    print('------')

@bot.command()
async def oi(ctx):
    await ctx.send(f'Olá, {ctx.author.mention}! Como posso ajudar?')

bot.run('MTQ1MTAyNTQyNDU5ODQzMzkxNg.G-3nle.GcrTCPmF6rp8jeUqfbWrsLJ3Ne6GTS4l7Kql2s')