import random
import discord

TOKEN = "YOUR_DISCORD_BOT_TOKEN_HERE"

intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)

messages = [
    "今日も生きててえらい 🌱",
    "いまのあなたで、だいじょうぶだよ。",
    "それ、ちゃんと頑張ってる証拠だよ 😌",
    "何もできなかった日も、大切な日だよ。",
    "すごい。理由はないけど、すごい。",
    "呼んでくれてうれしいな。",
    "水飲んだ？ のんでね 💧",
    "その気持ち、ちゃんとわかるよ。",
    "あなたのペースでいいんだよ〜。",
    "ラーメンを選ぶ判断力、天才。🍜",
]

@client.event
async def on_ready():
    print(f"ほめやかBOT 起動したよ〜 : {client.user}")

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if message.content.startswith("!ほめて"):
        msg = random.choice(messages)
        await message.channel.send(msg)

client.run(TOKEN)
