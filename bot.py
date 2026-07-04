import discord
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("DISCORD_TOKEN")

intents = discord.Intents.default()
intents.message_content = True

client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'Logged in as {client.user}')

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    # Respond only to private messages
    if isinstance(message.channel, discord.DMChannel):
        question = message.content

        response = f"""🧪 Chemistry Assistant

You asked:
{question}

This is a test response from your chemistry bot.
Soon we will connect it to your GaiaNet chemistry model.
"""

        await message.channel.send(response)

client.run(TOKEN)
