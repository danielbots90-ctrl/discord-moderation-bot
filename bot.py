import discord
from discord.ext import commands
from dotenv import load_dotenv
import os
import json

load_dotenv()

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

def cargar_palabras():
    with open("data/palabras.json", "r") as f:
        return json.load(f)

def guardar_palabras(data):
    with open("data/palabras.json", "w") as f:
        json.dump(data, f, indent=2)

PALABRAS_BLOQUEADAS = cargar_palabras()

def cargar_warns():
    with open("data/warns.json", "r") as f:
        return json.load(f)

def guardar_warns(data):
    with open("data/warns.json", "w") as f:
        json.dump(data, f, indent=2)

@bot.event
async def on_ready():
    print(f"Conectado como {bot.user}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    if message.content.startswith(bot.command_prefix):
        await bot.process_commands(message)
        return

    contenido = message.content.lower()
    if any(palabra in contenido for palabra in PALABRAS_BLOQUEADAS):
        await message.delete()
        await message.channel.send(
            f"{message.author.mention} mensaje eliminado por contenido inapropiado.",
            delete_after=5
        )
        return

    await bot.process_commands(message)
@bot.command()
@commands.has_permissions(manage_messages=True)
async def warn(ctx, member: discord.Member, *, razon: str = "Sin razón especificada"):
    """Advierte a un usuario"""
    warns = cargar_warns()
    user_id = str(member.id)
    
    if user_id not in warns:
        warns[user_id] = []
    
    warns[user_id].append(razon)
    guardar_warns(warns)
    
    cantidad = len(warns[user_id])
    embed = discord.Embed(title="⚠️ Advertencia", color=0xFFA500)
    embed.add_field(name="Usuario", value=member.mention)
    embed.add_field(name="Razón", value=razon)
    embed.add_field(name="Total de warns", value=f"{cantidad}/3")
    await ctx.send(embed=embed)
    
    if cantidad >= 3:
        await member.timeout(discord.utils.utcnow() + discord.timedelta(hours=1))
        await ctx.send(f"{member.mention} recibió timeout automático por 3 warns.")

@bot.command()
@commands.has_permissions(manage_messages=True)
async def warns(ctx, member: discord.Member):
    """Muestra los warns de un usuario"""
    data = cargar_warns()
    user_id = str(member.id)
    lista = data.get(user_id, [])
    
    embed = discord.Embed(title=f"Warns de {member.name}", color=0x5865F2)
    if lista:
        for i, razon in enumerate(lista, 1):
            embed.add_field(name=f"Warn {i}", value=razon, inline=False)
    else:
        embed.description = "Este usuario no tiene warns."
    await ctx.send(embed=embed)

@bot.command()
@commands.has_permissions(manage_messages=True)
async def clearwarns(ctx, member: discord.Member):
    """Limpia los warns de un usuario"""
    warns = cargar_warns()
    warns[str(member.id)] = []
    guardar_warns(warns)
    await ctx.send(f"Warns de {member.mention} eliminados.")

@bot.command()
@commands.has_permissions(manage_messages=True)
async def limpiar(ctx, cantidad: int = 5):
    """Elimina mensajes del canal"""
    await ctx.channel.purge(limit=cantidad + 1)
    await ctx.send(f"Se eliminaron {cantidad} mensajes.", delete_after=3)

@bot.command()
async def info(ctx, member: discord.Member = None):
    """Muestra info de un usuario"""
    member = member or ctx.author
    embed = discord.Embed(title=f"Info de {member.name}", color=0x5865F2)
    embed.add_field(name="ID", value=member.id)
    embed.add_field(name="Se unió el", value=member.joined_at.strftime("%d/%m/%Y"))
    embed.add_field(name="Cuenta creada", value=member.created_at.strftime("%d/%m/%Y"))
    embed.add_field(name="Roles", value=", ".join([r.name for r in member.roles[1:]]) or "Ninguno")
    embed.set_thumbnail(url=member.display_avatar.url)
    await ctx.send(embed=embed)

@bot.command()
async def reglas(ctx):
    """Muestra las reglas del servidor"""
    embed = discord.Embed(title="📋 Reglas del servidor", color=0x5865F2)
    embed.add_field(name="1", value="Respetá a todos los miembros", inline=False)
    embed.add_field(name="2", value="No spam ni flood", inline=False)
    embed.add_field(name="3", value="No contenido NSFW fuera de canales habilitados", inline=False)
    embed.set_footer(text="El incumplimiento resulta en warn o ban.")
    await ctx.send(embed=embed)

@bot.command()
async def ping(ctx):
    """Muestra la latencia del bot"""
    await ctx.send(f"Pong! `{round(bot.latency * 1000)}ms`")

@warn.error
@limpiar.error
@clearwarns.error
async def permisos_error(ctx, error):
    if isinstance(error, commands.MissingPermissions):
        await ctx.send("No tenés permisos para usar este comando.")

@bot.command()
@commands.has_permissions(administrator=True)
async def bloquear(ctx, *, palabra: str):
    palabra = palabra.lower()
    if palabra in PALABRAS_BLOQUEADAS:
        await ctx.send(f"`{palabra}` ya está en la lista.")
        return
    PALABRAS_BLOQUEADAS.append(palabra)
    guardar_palabras(PALABRAS_BLOQUEADAS)
    await ctx.send(f"`{palabra}` agregada a la lista de palabras bloqueadas.")

@bot.command()
@commands.has_permissions(administrator=True)
async def desbloquear(ctx, *, palabra: str):
    palabra = palabra.lower()
    if palabra not in PALABRAS_BLOQUEADAS:
        await ctx.send(f"`{palabra}` no está en la lista.")
        return
    PALABRAS_BLOQUEADAS.remove(palabra)
    guardar_palabras(PALABRAS_BLOQUEADAS)
    await ctx.send(f"`{palabra}` eliminada de la lista.")
bot.run(os.getenv("DISCORD_TOKEN"))