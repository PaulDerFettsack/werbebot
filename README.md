# Discord Werbebot 🎉

Ein Discord Bot, der automatisch alle 6 Stunden Werbung-Embeds in einen bestimmten Kanal sendet.

## Features ✨

- ⏰ Automatische Werbungen alle 6 Stunden
- 📝 Schöne formatierte Embeds mit Bildern
- 🔧 Einfach konfigurierbar via `.env` Datei
- 🧪 Test-Kommando zum manuellen Testen
- 📊 Fehlerverwaltung und Logging

## Voraussetzungen

- Python 3.8 oder höher
- Discord Bot Token (von Discord Developer Portal)
- Kanal-ID wo die Werbung gesendet werden soll

## Installation

### 1. Dependencies installieren

```bash
pip install -r requirements.txt
```

### 2. .env Datei erstellen

Kopiere `.env.example` zu `.env` und passe die Werte an:

```bash
cp .env.example .env
```

Dann editiere die `.env` Datei:

```env
DISCORD_TOKEN=dein_bot_token_hier
ADVERTISEMENT_CHANNEL_ID=123456789012345678
ADVERTISEMENT_INTERVAL_HOURS=6
BOT_PREFIX=!
```

## Bot-Token beschaffen

1. Gehe zu [Discord Developer Portal](https://discord.com/developers/applications)
2. Klicke auf "New Application" und gib einen Namen ein
3. Gehe zum Tab "Bot" und klicke "Add Bot"
4. Unter "TOKEN" kannst du den Token kopieren
5. Setze die Berechtigungen: `Send Messages`, `Embed Links`
6. Gehe zu "OAuth2" → "URL Generator" und wähle Scopes: `bot`
7. Berechtigungen wählen: `Send Messages`, `Embed Links`
8. Kopiere die generierte URL und öffne sie zum Bot zum Server einzuladen

## Kanal-ID finden

1. Aktiviere "Developer Mode" in Discord (User Settings → Advanced → Developer Mode)
2. Klicke mit Rechtsklick auf den Kanal → "Copy Channel ID"
3. Füge diese ID in die `.env` Datei ein

## Bot starten

```bash
python bot.py
```

Du solltest sehen:
```
✅ Bot ist online als YourBot#1234
📢 Werbebot gestartet - sendet alle 6 Stunden eine Werbung
```

## Kommandos

### `/testwerbung`
Sendet sofort eine Test-Werbung in den konfigurierten Kanal.

```
!testwerbung
```

### `/stop` (nur für Bot-Owner)
Stoppt den Bot.

```
!stop
```

## Anpassungen

### Werbung-Inhalte ändern

Öffne `bot.py` und ändere die Embed-Inhalte in der `send_advertisement()` Funktion:

```python
embed = discord.Embed(
    title="Dein Titel",
    description="Deine Beschreibung",
    color=discord.Color.blue()
)

embed.add_field(name="Feld 1", value="Wert 1", inline=False)
embed.add_field(name="Feld 2", value="Wert 2", inline=False)
```

### Farben anpassen

```python
discord.Color.red()      # Rot
discord.Color.blue()     # Blau
discord.Color.green()    # Grün
discord.Color.gold()     # Gold
discord.Color.purple()   # Lila
discord.Color.from_rgb(255, 0, 0)  # Eigene RGB
```

### Interval ändern

In der `.env` Datei:
```env
ADVERTISEMENT_INTERVAL_HOURS=6  # Ändere das zu deinem gewünschten Wert
```

## Troubleshooting

### Bot kommt nicht online
- Überprüfe deinen Token in der `.env` Datei
- Stelle sicher, dass der Bot die Berechtigung "Send Messages" hat

### Werbung wird nicht gesendet
- Überprüfe die Kanal-ID (Developer Mode aktivieren)
- Stelle sicher, dass der Bot Nachrichten in dem Kanal senden darf
- Verwende `!testwerbung` zum Testen

### Dependencies nicht gefunden
```bash
pip install -r requirements.txt --upgrade
```

## Sicherheit

⚠️ **WICHTIG**: Teile deinen Bot-Token mit niemanden und commitete die `.env` Datei nie in Git!

```bash
# .gitignore
.env
__pycache__/
*.pyc
```

## Support & Weitere Infos

- [discord.py Dokumentation](https://discordpy.readthedocs.io/)
- [Discord Developer Docs](https://discord.com/developers/docs)
- [Embed Builder](https://discohook.org/)

---

Made with ❤️ für deine Discord Community
