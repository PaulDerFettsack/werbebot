import discord
from discord.ext import commands, tasks
import config
from datetime import datetime

# Intents aktivieren
intents = discord.Intents.default()
intents.message_content = True

# Bot erstellen
bot = commands.Bot(command_prefix=config.BOT_PREFIX, intents=intents)

# Event: Bot ist online
@bot.event
async def on_ready():
    print(f"📢 Werbebot gestartet - sendet alle {config.ADVERTISEMENT_INTERVAL_HOURS} Stunden eine Werbung")
    
    # Task starten
    if not send_advertisement.is_running():
        send_advertisement.start()


# Task: Werbung alle 6 Stunden senden
@tasks.loop(hours=config.ADVERTISEMENT_INTERVAL_HOURS)
async def send_advertisement():
    try:
        channel = bot.get_channel(config.ADVERTISEMENT_CHANNEL_ID)
        
        if channel is None:
            print(f"❌ Kanal mit ID {config.ADVERTISEMENT_CHANNEL_ID} nicht gefunden!")
            return
        
        # Embed erstellen (Werbung)
        embed = discord.Embed(
            title="🔴 IMPOSTOR LOUNGE 🔴",
            description="**Willkommen zum epischsten Among Us Server!** 🚀\nTreff dich mit tollen Leuten und spiele epische Runden Among Us!\nEgal ob Anfänger oder Pro - hier ist Platz für ALLE! 🎮✨",
            color=discord.Color.from_rgb(255, 50, 50),
            timestamp=datetime.now()
        )
        
        # Felder hinzufügen
        embed.add_field(
            name="👾 Was erwartet dich hier?",
            value="🎪 Tägliche Among Us Games mit der Community\n🏆 Ranked Matches & Turniere mit Prizes\n🎯 Verschiedene Schwierigkeitsstufen (Casual bis Hardcore)\n💬 Aktive & freundliche Community\n🎉 Regelmäßige Events & Challenges\n⚡ Schnelle Matchmaking in Voice Channels",
            inline=False
        )
        
        embed.add_field(
            name="🚀 Starten wir durch!",
            value="✅ Schließ dich jetzt an und sag **HI** im willkommens Kanal\n🎙️ Hop in einen Voice-Channel und finde dein Squad\n🔥 Warte nicht - der nächste Game startet bald!\n→ **Jetzt beitreten und der Impostor Community anschließen!**",
            inline=False
        )
        
        embed.add_field(
            name="🏅 Server Features:",
            value="📊 Level & Ranking System\n🎖️ Custom Rollen basierend auf Skill\n📱 Among Us Mod Support \n🤖 Automatische Match-Erstellung\n⏰ Feste Spielzeiten für Turniere\n🎁 Rewards & Achievements freischalten",
            inline=False
        )
        
        # Footer
        embed.set_footer(
            text=f"Werbebot | {datetime.now().strftime('%H:%M:%S')}",
            icon_url=bot.user.avatar.url if bot.user.avatar else None
        )
        
        # Nachricht senden
        await channel.send(embed=embed)
        print(f"✅ Werbung gesendet um {datetime.now().strftime('%d.%m.%Y %H:%M:%S')}")
        
    except Exception as e:
        print(f"❌ Fehler beim Senden der Werbung: {e}")


# Task starten, wenn Bot online ist
@send_advertisement.before_loop
async def before_send_advertisement():
    await bot.wait_until_ready()


# Kommando zum manuellen Testen
@bot.command(name='testwerbung')
async def test_advertisement(ctx):
    """Sendet sofort eine Test-Werbung"""
    try:
        channel = bot.get_channel(config.ADVERTISEMENT_CHANNEL_ID)
        
        if channel is None:
            await ctx.send(f"❌ Kanal mit ID {config.ADVERTISEMENT_CHANNEL_ID} nicht gefunden!")
            return
        
        # Embed erstellen
        embed = discord.Embed(
            title="🔴 IMPOSTOR LOUNGE - TEST 🔴",
            description="**Test-Werbung der Impostor Lounge!** ✅\nDer Bot funktioniert perfekt und ist bereit zum Starten! 🚀",
            color=discord.Color.from_rgb(255, 50, 50),
            timestamp=datetime.now()
        )
        
        embed.add_field(
            name="✅ Status",
            value="🟢 Bot ist **ONLINE** und funktioniert korrekt!\n📢 Automatische Werbungen sind **AKTIV**\n🎮 Ready für Among Us Sessions!\n💪 Die Impostor Lounge ist bereit zu rocken! 🔥",
            inline=False
        )
        
        embed.set_footer(
            text=f"Test um {datetime.now().strftime('%H:%M:%S')}",
            icon_url=bot.user.avatar.url if bot.user.avatar else None
        )
        
        await channel.send(embed=embed)
        await ctx.send("✅ Test-Werbung gesendet!")
        
    except Exception as e:
        await ctx.send(f"❌ Fehler: {e}")


# Kommando zum Stoppen
@bot.command(name='stop')
@commands.is_owner()
async def stop_bot(ctx):
    """Stoppt den Bot (nur für Owner)"""
    await ctx.send("🛑 Bot wird heruntergefahren...")
    await bot.close()


# Fehlerbehandlung
@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(f"❌ Fehler: {error}")
    elif isinstance(error, commands.NotOwner):
        await ctx.send("❌ Du hast keine Berechtigung für diesen Befehl!")
    else:
        await ctx.send(f"❌ Ein Fehler ist aufgetreten: {error}")


# Bot starten
if __name__ == "__main__":
    if not config.DISCORD_TOKEN:
        print("❌ FEHLER: DISCORD_TOKEN nicht in .env Datei gefunden!")
        print("   Bitte erstelle eine .env Datei mit deinem Bot-Token")
        exit(1)
    
    if config.ADVERTISEMENT_CHANNEL_ID == 0:
        print("❌ FEHLER: ADVERTISEMENT_CHANNEL_ID nicht in .env Datei gesetzt!")
        print("   Bitte setze die Kanal-ID in der .env Datei")
        exit(1)
    
    bot.run(config.DISCORD_TOKEN)
