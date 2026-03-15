import discord
from discord.ext import commands
from discord import app_commands
import random

intents = discord.Intents.default()
intents.messages = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

# Réponses possibles
reponses = ["eee flemme", "je sais pas"]

# Commandes de base
@bot.tree.command(name="ban", description="Bannir un membre")
@app_commands.describe(membre="Le membre à bannir", raison="La raison du bannissement")
async def ban(interaction: discord.Interaction, membre: discord.Member, raison: str = None):
    await interaction.response.send_message(random.choice(reponses))

@bot.tree.command(name="kick", description="Expulser un membre")
@app_commands.describe(membre="Le membre à expulser", raison="La raison de l'expulsion")
async def kick(interaction: discord.Interaction, membre: discord.Member, raison: str = None):
    await interaction.response.send_message(random.choice(reponses))

@bot.tree.command(name="timeout", description="Mettre un membre en timeout")
@app_commands.describe(membre="Le membre à timeout", duree="Durée en minutes", raison="La raison du timeout")
async def timeout(interaction: discord.Interaction, membre: discord.Member, duree: int, raison: str = None):
    await interaction.response.send_message(random.choice(reponses))

@bot.tree.command(name="clear", description="Supprimer des messages")
@app_commands.describe(nombre="Nombre de messages à supprimer")
async def clear(interaction: discord.Interaction, nombre: int):
    await interaction.response.send_message(random.choice(reponses))

@bot.tree.command(name="mute", description="Rendre muet un membre")
@app_commands.describe(membre="Le membre à rendre muet", raison="La raison du mute")
async def mute(interaction: discord.Interaction, membre: discord.Member, raison: str = None):
    await interaction.response.send_message(random.choice(reponses))

@bot.tree.command(name="unmute", description="Retirer le mute d'un membre")
@app_commands.describe(membre="Le membre à unmute")
async def unmute(interaction: discord.Interaction, membre: discord.Member):
    await interaction.response.send_message(random.choice(reponses))

@bot.tree.command(name="warn", description="Avertir un membre")
@app_commands.describe(membre="Le membre à avertir", raison="La raison de l'avertissement")
async def warn(interaction: discord.Interaction, membre: discord.Member, raison: str = None):
    await interaction.response.send_message(random.choice(reponses))

@bot.tree.command(name="lock", description="Verrouiller un salon")
async def lock(interaction: discord.Interaction):
    await interaction.response.send_message(random.choice(reponses))

@bot.tree.command(name="unlock", description="Déverrouiller un salon")
async def unlock(interaction: discord.Interaction):
    await interaction.response.send_message(random.choice(reponses))

@bot.tree.command(name="ping", description="Vérifier la latence du bot")
async def ping(interaction: discord.Interaction):
    await interaction.response.send_message(random.choice(reponses))

@bot.tree.command(name="help", description="Affiche l'aide")
async def help(interaction: discord.Interaction):
    await interaction.response.send_message(random.choice(reponses))

@bot.tree.command(name="info", description="Affiche des informations")
async def info(interaction: discord.Interaction):
    await interaction.response.send_message(random.choice(reponses))

@bot.tree.command(name="userinfo", description="Affiche les informations d'un utilisateur")
@app_commands.describe(membre="Le membre dont tu veux les infos")
async def userinfo(interaction: discord.Interaction, membre: discord.Member = None):
    await interaction.response.send_message(random.choice(reponses))

@bot.tree.command(name="serverinfo", description="Affiche les informations du serveur")
async def serverinfo(interaction: discord.Interaction):
    await interaction.response.send_message(random.choice(reponses))

@bot.tree.command(name="announce", description="Faire une annonce")
@app_commands.describe(message="Le message à annoncer")
async def announce(interaction: discord.Interaction, message: str):
    await interaction.response.send_message(random.choice(reponses))

# Événement de connexion
@bot.event
async def on_ready():
    print(f"Bot connecté en tant que {bot.user}")
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} command(s)")
    except Exception as e:
        print(e)

bot.run("TON_TOKEN_DISCORD")
