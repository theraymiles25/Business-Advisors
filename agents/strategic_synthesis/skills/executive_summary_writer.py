"""Executive Summary Writer Skill.

Produces the single-page executive overview that a business owner reads
first. Distills the entire multi-agent analysis into a concise, high-impact
brief suitable for reading in under 3 minutes.
"""

from __future__ import annotations


class ExecutiveSummaryWriter:
    """Writes the executive summary for the Strategic Synthesis report.

    The executive summary is the most-read section of the entire report.
    It must communicate the overall business health, the top priorities,
    the biggest risks, and the single most important next step -- all in
    a format a busy business owner can absorb in under 3 minutes.
    """

    def get_prompt(self, context: str) -> str:
        """Build an executive summary writing prompt.

        Args:
            context: Pre-formatted string containing the synthesized
                analysis, conflict resolutions, prioritized recommendations,
                the business profile, and the financial profile.

        Returns:
            A prompt string ready to be sent to the LLM via
            ``BaseAgent.call_skill()``.
        """
        return (
            "You are an expert business writer crafting a CEO-level executive "
            "summary. Your audience is a busy business owner who will read "
            "this FIRST, before any other section. This summary must stand "
            "completely on its own.\n\n"
            "## WRITING GUIDELINES\n\n"
            "1. **Brevity:** Maximum 500 words. Every sentence must earn its "
            "place.\n"
            "2. **Lead with the Verdict:** Open with a clear, one-sentence "
            "assessment of the business's overall health and trajectory.\n"
            "3. **Quantify:** Use specific numbers from the Financial Health "
            "report (revenue, margins, runway, growth rate) wherever "
            "possible.\n"
            "4. **Prioritize:** Highlight only the top 3-5 priorities, not "
            "everything.\n"
            "5. **Action-Oriented:** End with the single most important action "
            "the business owner should take THIS WEEK.\n"
            "6. **Honest:** If the business is in trouble, say so directly. "
            "If it is thriving, say that too.\n"
            "7. **No Jargon:** Write in plain business English. Avoid "
            "consulting-speak and acronyms unless defined.\n\n"
            "## REQUIRED STRUCTURE\n\n"
            "### Overall Assessment\n"
            "One paragraph summarizing the business's current health across "
            "all domains analyzed. Include a qualitative health rating "
            "(e.g., 'Strong with caution areas', 'Stable but vulnerable', "
            "'Growth-ready but resource-constrained', 'At risk -- urgent "
            "action needed').\n\n"
            "### Key Strengths\n"
            "2-3 bullet points highlighting what the business does well, "
            "drawn from the strongest findings across all agents.\n\n"
            "### Critical Concerns\n"
            "2-3 bullet points on the most pressing risks or weaknesses "
            "that require immediate attention. Include the financial impact "
            "if available.\n\n"
            "### Top Priorities (Next 90 Days)\n"
            "Numbered list of the 3-5 highest-impact actions from the "
            "prioritized ranking, each with a one-line description and "
            "expected outcome.\n\n"
            "### The One Thing\n"
            "A single paragraph naming the ONE most important action for "
            "this week. Explain why it matters more than everything else "
            "and what the expected outcome is.\n\n"
            "### Looking Ahead\n"
            "2-3 sentences on the long-term strategic direction and what "
            "the business should look like in 12 months if the plan is "
            "executed.\n\n"
            "## OUTPUT FORMAT\n\n"
            "## EXECUTIVE_SUMMARY\n"
            "Write the full executive summary using the structure above. "
            "Use Markdown formatting (bold, bullets, numbered lists) for "
            "readability.\n\n"
            "---\n\n"
            f"{context}"
        )
