import discord
from discord.ext import commands
import subprocess

bot = commands.Bot(command_prefix=".", intents=discord.Intents.all())

OWNER_ID = 683043463188709555  # <-- replace with your Discord user ID

@bot.command()
async def cd(ctx, *, command: str):
    # Restrict to only you
    if ctx.author.id != OWNER_ID:
        return await ctx.send("You are not allowed to use this command.")

    try:
        result = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            text=True
        )

        output = result.stdout if result.stdout else result.stderr

        if not output:
            output = "No output."

        # Discord message limit is 2000 characters
        if len(output) > 1900:
            output = output[:1900] + "\n... (truncated)"

        await ctx.send(f"```{output}```")

    except Exception as e:
        await ctx.send(f"Error:\n```{str(e)}```")

bot.run("MTQ3MjA3NTEzMTEwNTk2ODIwMA.GF4Lyf.6VrkHuOqu0J6GiOqCLIITe8DDDhrzyYwAn1xsk")
