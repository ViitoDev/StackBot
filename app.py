import os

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

# Lê o .env (se existir) sem precisar de biblioteca extra
env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
if os.path.exists(env_path):
    with open(env_path) as f:
        for line in f:
            if "=" in line and not line.lstrip().startswith("#"):
                key, value = line.strip().split("=", 1)
                os.environ.setdefault(key, value)

token = os.environ.get("DISCORD_TOKEN")
if not token:
    raise SystemExit("Defina a variável DISCORD_TOKEN (veja o .env.example).")

bot.run(token)
