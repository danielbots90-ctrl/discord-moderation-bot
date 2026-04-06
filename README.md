# Discord Moderation Bot 🤖

A self-hosted Discord bot focused on moderation and server management, built with Python and discord.py.

## Features

- **Auto-moderation** — Automatically deletes messages containing blocked words
- **Warn system** — Warn users with custom reasons. Automatic 1-hour timeout at 3 warns
- **Blocked words management** — Add/remove blocked words with commands, persists across restarts
- **Bulk delete** — Clear multiple messages from a channel at once
- **User info** — Display detailed info about any server member
- **Server rules** — Show server rules as a formatted embed

## Commands

| Command | Description | Permission |
|---|---|---|
| `!warn @user reason` | Warn a user | Manage Messages |
| `!warns @user` | Show warns of a user | Manage Messages |
| `!clearwarns @user` | Clear all warns of a user | Manage Messages |
| `!limpiar [amount]` | Delete messages (default: 5) | Manage Messages |
| `!bloquear word` | Add a word to the blocklist | Administrator |
| `!desbloquear word` | Remove a word from the blocklist | Administrator |
| `!listabloqueadas` | Show all blocked words | Administrator |
| `!info [@user]` | Show user info | Everyone |
| `!reglas` | Show server rules | Everyone |
| `!ping` | Show bot latency | Everyone |

## Setup

**1. Clone the repository**

git clone https://github.com/danielbots90-ctrl/discord-moderation-bot
cd discord-moderation-bot

**2. Install dependencies**

pip install discord.py python-dotenv

**3. Configure environment**

Create a `.env` file in the root folder:

DISCORD_TOKEN=your_token_here

**4. Run**

python bot.py

## Built with

- [discord.py](https://discordpy.readthedocs.io/)
- Python 3.14