import discord
from discord import app_commands
import asyncio
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.cron import CronTrigger
import pytz
import os
from dotenv import load_dotenv

load_dotenv()


class MyClient(discord.Client):
    def __init__(self):
        super().__init__(intents=discord.Intents.default(), application_id=os.getenv("APPLICATION_ID"))
        self.tree = app_commands.CommandTree(self)

    async def setup_hook(self):
        guild = discord.Object(id=os.getenv("GUILD_ID"))
        self.tree.copy_global_to(guild=guild)
        await self.tree.sync(guild=guild)
        print("Commands synced!")

# ── Config ────────────────────────────────────────────────────────────────────
MESSAGE     = "@everyone Your scheduled message here!"
EST         = pytz.timezone("America/New_York")

intents = discord.Intents.default()
client = MyClient()
# ── Bot setup ─────────────────────────────────────────────────────────────────
scheduler = AsyncIOScheduler(timezone=EST)

@client.tree.command(name="test-send", description="Send a test @everyone message")
async def test_send(interaction: discord.Interaction):
    channel = client.get_channel(int(os.getenv("CHANNEL_ID")))
    if channel:
        message = f"@everyone Office hours with ATC are available today! Join us in MALA2301 from 12:00pm to 4:00pm!"
        await channel.send(message)
        await interaction.response.send_message(f"Test message sent to #{channel.name}", ephemeral=True)
    else:
        await interaction.response.send_message("Channel not found — check CHANNEL_ID", ephemeral=True)


async def send_MWF_message():
    channel = client.get_channel(os.getenv("CHANNEL_ID"))
    if channel:
        message = f"@everyone Office hours with ATC are available today! Join us in MALA2301 from 12:00pm to 4:00pm!"
        await channel.send(message)
        print(f"Message sent to #{channel.name}")
    else:
        print("Channel not found — check CHANNEL_ID")


async def send_TR_message():
    channel = client.get_channel(os.getenv("CHANNEL_ID"))
    if channel:
        message = f"@everyone Office hours with ATC are available today! Join us on zoom from 5:00pm to 9:00pm!"
        await channel.send(message)
        print(f"Message sent to #{channel.name}")
    else:
        print("Channel not found — check CHANNEL_ID")

@client.event
async def on_ready():
    print(f"Logged in as {client.user}")

    scheduler.add_job(
        send_MWF_message,
        CronTrigger(day_of_week="mon,wed,fri", hour=12, minute=0, timezone=EST),
        id="MWF_12pm"
    )

    scheduler.add_job(
        send_TR_message,
        CronTrigger(day_of_week="tue,thu", hour=17, minute=0, timezone=EST),
        id="TR_5pm"
    )

    scheduler.start()
    print("Scheduler started. Waiting for scheduled times...")

client.run(os.getenv("BOT_TOKEN"))