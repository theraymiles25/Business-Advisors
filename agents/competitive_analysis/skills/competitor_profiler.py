"""Competitor Profiler Skill.

Generates structured profiles for each known or inferred competitor,
covering their positioning, offerings, strengths, weaknesses, and
strategic trajectory.
"""

from __future__ import annotations


class CompetitorProfiler:
    """Creates detailed, structured profiles for individual competitors.

    Each profile covers company overview, core offerings, target segments,
    estimated market share, key strengths, vulnerabilities, and strategic
    direction.  The output uses ``## SECTION_NAME`` markers so the parent
    agent can parse and merge results into the full competitive report.
    """

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for competitor profiling.

        Parameters
        ----------
        context:
            Pre-formatted string containing the business profile, financial
            profile, known competitors, and any prior-agent findings that
            are relevant to the profiling task.

        Returns
        -------
        str
            The complete prompt to send to the LLM.
        """
        return (
            "You are a competitive-intelligence analyst tasked with building "
            "detailed competitor profiles.\n\n"
            "Using the context below, produce a structured profile for every "
            "competitor you can identify -- both those explicitly listed and "
            "any significant players you can infer from industry knowledge.\n\n"
            f"{context}\n\n"
            "For EACH competitor, output a block using the following template. "
            "Repeat the template for every competitor.\n\n"
            "## COMPETITOR_PROFILE\n"
            "### Competitor Name\n"
            "**Overview:** One-paragraph company description and market "
            "positioning.\n"
            "**Founded / HQ:** Year founded and headquarters location (if known "
            "or estimable).\n"
            "**Core Offerings:** Bullet list of primary products or services.\n"
            "**Target Segments:** The customer segments they focus on.\n"
            "**Estimated Size:** Revenue range, employee count, or market-share "
            "estimate. Mark any figures as estimates.\n"
            "**Growth Trajectory:** Growing, stable, declining -- with brief "
            "supporting evidence.\n"
            "**Key Strengths:**\n"
            "- Strength 1\n"
            "- Strength 2\n"
            "**Key Vulnerabilities:**\n"
            "- Vulnerability 1\n"
            "- Vulnerability 2\n"
            "**Strategic Direction:** What the competitor appears to be "
            "investing in or pivoting toward.\n"
            "**Threat Level to Client:** LOW / MEDIUM / HIGH -- with one-line "
            "justification.\n\n"
            "After all profiles, add:\n\n"
            "## COMPETITOR_SUMMARY\n"
            "A concise paragraph ranking the competitors by threat level and "
            "explaining the overall competitive pressure the client faces."
        )
