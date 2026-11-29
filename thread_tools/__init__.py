from .thread_tools import ThreadTools


async def setup(bot):
    await bot.add_cog(ThreadTools(bot))
