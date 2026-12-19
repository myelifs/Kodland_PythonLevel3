import base64
import os

import aiohttp
import discord
from discord.ext import commands
from dotenv import load_dotenv

from database import TaskDatabase

load_dotenv()
DISCORD_TOKEN = os.getenv("")
REVE_API_KEY = os.getenv("")
REVE_API_URL = "https://api.reve.com/v1/image/create"
IMAGES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images")

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix="!", intents=intents)
db = TaskDatabase(os.getenv("DB_PATH", "tasks.db"))


async def generate_badge(task_id: int, description: str) -> str:
    """Reve API ile görev için rozet görseli üretir ve dosya yolunu döndürür."""
    if not REVE_API_KEY:
        raise RuntimeError("REVE_API_KEY tanımlı değil.")
    prompt = (
        f"A colorful celebratory achievement badge poster for completing the task: "
        f"'{description}'. Confetti, trophy, festive, flat illustration."
    )
    headers = {
        "Authorization": f"Bearer {REVE_API_KEY}",
        "Accept": "application/json",
        "Content-Type": "application/json",
    }
    payload = {"prompt": prompt, "aspect_ratio": "1:1"}
    async with aiohttp.ClientSession() as session:
        async with session.post(REVE_API_URL, json=payload, headers=headers) as resp:
            if resp.status != 200:
                raise RuntimeError(f"Reve API hatası {resp.status}: {await resp.text()}")
            data = await resp.json()
    image_b64 = data.get("image")
    if not image_b64:
        raise RuntimeError("Reve API görsel döndürmedi.")
    os.makedirs(IMAGES_DIR, exist_ok=True)
    path = os.path.join(IMAGES_DIR, f"task_{task_id}.png")
    with open(path, "wb") as f:
        f.write(base64.b64decode(image_b64))
    return path


@bot.event
async def on_ready():
    print(f"{bot.user} olarak giriş yapıldı")


@bot.command()
async def add_task(ctx, *, description: str):
    try:
        db.add_task(description)
    except ValueError as e:
        await ctx.send(str(e))
        return
    await ctx.send("Görev eklendi! Tüm görevleri görmek için !show_tasks yazın.")


@bot.command()
async def delete_task(ctx, task_id: int):
    if db.delete_task(task_id):
        await ctx.send(f"{task_id} numaralı görev silindi.")
    else:
        await ctx.send(f"{task_id} numaralı görev bulunamadı.")


@bot.command()
async def show_tasks(ctx):
    tasks = db.get_tasks()
    if not tasks:
        await ctx.send("Hiç göreviniz yok.")
        return
    lines = [f"{tid}: {desc} (Tamamlandı: {'✅' if done else '❎'})" for tid, desc, done in tasks]
    await ctx.send("Görev listesi:\n" + "\n".join(lines))


@bot.command()
async def complete_task(ctx, task_id: int):
    task = db.get_task(task_id)
    if not task:
        await ctx.send(f"{task_id} numaralı görev bulunamadı.")
        return
    db.complete_task(task_id)
    await ctx.send(f"{task_id} numaralı görev tamamlandı olarak işaretlendi.")
    await ctx.send(f"Tebrikler {ctx.author.mention}! Tamamladığın görev: **{task[1]}**")


@bot.command()
async def celebrate(ctx, task_id: int):
    task = db.get_task(task_id)
    if not task:
        await ctx.send(f"{task_id} numaralı görev bulunamadı.")
        return
    if not task[2]:
        await ctx.send(f"{task_id} numaralı görev henüz tamamlanmadı. Önce !complete_task {task_id} yazın.")
        return
    await ctx.send("Kutlama rozetin hazırlanıyor...")
    try:
        path = await generate_badge(task_id, task[1])
    except Exception as e:
        await ctx.send(f"Görsel oluşturulamadı: {e}")
        return
    await ctx.send(f"{task_id} numaralı görevin rozeti: {task[1]}", file=discord.File(path))


@bot.event
async def on_command_error(ctx, error):
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send(f"Eksik parametre: {error.param.name}. Kullanım: !{ctx.command.name} {ctx.command.signature}")
    elif isinstance(error, commands.BadArgument):
        await ctx.send("Geçersiz parametre. Görev numarası bir sayı olmalı.")
    elif isinstance(error, commands.CommandNotFound):
        await ctx.send("Bilinmeyen komut. Kullanılabilir komutlar: !add_task, !delete_task, !show_tasks, !complete_task, !celebrate")
    else:
        await ctx.send(f"Bir hata oluştu: {error}")


if __name__ == "__main__":
    if not DISCORD_TOKEN:
        raise SystemExit("")
    bot.run(DISCORD_TOKEN)
