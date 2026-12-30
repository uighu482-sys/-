import os
import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"شغال باسم {bot.user}")

@bot.event
async def on_message(message):
    if message.author.bot:
        return
    if message.content.strip() in ["السلام عليكم", "سلام", "هاي", "هلو"]:
        await message.reply("أهلاً فيك ✨ نورت السيرفر")
    await bot.process_commands(message)

@bot.command()
@commands.has_permissions(manage_channels=True)
async def lock(ctx):
    await ctx.channel.set_permissions(ctx.guild.default_role, send_messages=False)
    await ctx.send("🔒 تم قفل الشات.")

@bot.command()
@commands.has_permissions(manage_channels=True)
async def unlock(ctx):
    await ctx.channel.set_permissions(ctx.guild.default_role, send_messages=True)
    await ctx.send("🔓 تم فتح الشات.")

@bot.command()
@commands.has_permissions(kick_members=True)
async def kick(ctx, member: discord.Member, *, reason="بدون سبب"):
    await member.kick(reason=reason)
    await ctx.send(f"👢 تم طرد {member.mention} | السبب: {reason}")

@bot.command()
@commands.has_permissions(ban_members=True)
async def ban(ctx, member: discord.Member, *, reason="بدون سبب"):
    await member.ban(reason=reason)
    await ctx.send(f"🔨 تم حظر {member.mention} | السبب: {reason}")

@bot.command()
@commands.has_permissions(moderate_members=True)
async def warn(ctx, member: discord.Member, *, reason="مخالفة"):
    await ctx.send(f"⚠️ تحذير لـ {member.mention} | السبب: {reason}")

@bot.command()
async def event(ctx, *, title):
    embed = discord.Embed(title="🎉 فعالية جديدة", description=title, color=0xFFB6C1)
    msg = await ctx.send(embed=embed)
    await msg.add_reaction("✅")

token = os.getenv("DISCORD_TOKEN")
bot.run(token)
