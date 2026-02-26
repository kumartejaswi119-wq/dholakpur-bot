

import discord
from discord.ext import tasks
from mcstatus import JavaServer

# =========================
# CONFIG
# =========================
TOKEN = "MTQ3MzY1NTQ2ODI5MDM0NzAwOA.GNcAHF.ZFNwUVE8SuPHNJTdeO8iR_hRvKB6NYdFA9S9XY"
CHANNEL_ID = 1473609626791706644

SERVER_HOST = "high-perf-12.lordcloud.ovh"
SERVER_PORT = 25518

DISPLAY_JAVA_IP = "dholkarpur.lordcloud.fun"
DISPLAY_JAVA_PORT = "25518"

BEDROCK_IP = "play.dholakpur.fun"
BEDROCK_PORT = "19132"
# =========================

intents = discord.Intents.default()
client = discord.Client(intents=intents)

status_message = None


@client.event
async def on_ready():
    global status_message

    print(f"Logged in as {client.user}")

    channel = client.get_channel(CHANNEL_ID)

    if channel is None:
        print("Channel not found. Check CHANNEL_ID.")
        return

    # Send initial message
    embed = discord.Embed(
        title="🖥 DHOLAKPUR CONTROL PANEL",
        description="```Initializing monitor...```",
        color=0x2b2d31
    )

    status_message = await channel.send(embed=embed)

    update_status.start()


@tasks.loop(seconds=15)
async def update_status():
    global status_message

    try:
        server = JavaServer.lookup(f"{SERVER_HOST}:{SERVER_PORT}")
        status = server.status()

        online_players = status.players.online
        max_players = status.players.max
        version = status.version.name
        latency = round(status.latency)

        state = "🟢 ONLINE"
        color = 0x00ff88

    except Exception as e:
        online_players = 0
        max_players = 0
        version = "Unknown"
        latency = "-"
        state = "🔴 OFFLINE"
        color = 0xff4444

    panel = (
        "╔══════════════════════╗\n"
        "   🌍 DHOLAKPUR SMP\n"
        "╠══════════════════════╣\n"
        f" Status   : {state}\n"
        f" Players  : {online_players}/{max_players}\n"
        f" Version  : {version}\n"
        f" Ping     : {latency} ms\n\n"
        f" JAVA     : {DISPLAY_JAVA_IP}:{DISPLAY_JAVA_PORT}\n"
        f" BEDROCK  : {BEDROCK_IP}:{BEDROCK_PORT}\n"
        "╚══════════════════════╝"
    )

    embed = discord.Embed(
        description=f"```{panel}```",
        color=color
    )

    if status_message:
        await status_message.edit(embed=embed)

import os
client.run(os.getenv("TOKEN"))