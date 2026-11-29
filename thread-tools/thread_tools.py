import discord
from discord.ext import commands


class ThreadTools(commands.Cog):
    """Ticket classification and conversation tools."""

    CATEGORIES = {
        "Partnerships": [
            "partnership", "partner", "collaboration",
            "affiliate", "advertisement"
        ],
        "Staff Applications": [
            "application", "staff", "moderator",
            "administrator", "recruitment"
        ],
        "Reports": [
            "report", "harassment", "scam",
            "abuse", "violation"
        ],
        "Technical Support": [
            "error", "bug", "broken",
            "issue", "technical", "problem"
        ],
        "General Support": [
            "help", "question", "inquiry",
            "assistance", "support"
        ]
    }

    def __init__(self, bot):
        self.bot = bot

    def classify_text(self, content):
        content = content.lower()
        results = {}

        for category, keywords in self.CATEGORIES.items():
            matches = [
                word for word in keywords
                if word in content
            ]
            results[category] = matches

        best_category = max(
            results,
            key=lambda category: len(results[category])
        )

        if not results[best_category]:
            best_category = "Unclassified"

        return {
            "category": best_category,
            "matches": results.get(best_category, [])
        }

    @commands.command(name="classify")
    async def classify(self, ctx, *, content: str):
        result = self.classify_text(content)

        embed = discord.Embed(
            title="Ticket Classification",
            color=discord.Color.blurple()
        )

        embed.add_field(
            name="Category",
            value=result["category"],
            inline=True
        )

        embed.add_field(
            name="Matched Keywords",
            value=", ".join(result["matches"]) or "None",
            inline=True
        )

        embed.set_footer(text="Thread Tools")

        await ctx.send(embed=embed)


async def setup(bot):
    await bot.add_cog(ThreadTools(bot))
