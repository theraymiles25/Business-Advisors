"""Adjacency Finder Skill.

Identifies offerings the business could add with minimal new capability
by leveraging existing skills, customer relationships, channels, and
infrastructure.
"""

from __future__ import annotations


class AdjacencyFinder:
    """Discovers adjacent product and service opportunities from existing capabilities."""

    SKILL_NAME = "adjacency_finder"

    # Adjacency dimensions to evaluate against.
    ADJACENCY_AXES = [
        "capability",    # Can deliver using existing skills / expertise
        "customer",      # Can sell to existing customer base
        "channel",       # Can distribute through existing channels
        "technology",    # Can build on existing tech / infrastructure
        "brand",         # Brand credibility extends naturally
    ]

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for identifying adjacent opportunities.

        Args:
            context: Formatted business and financial profile text from the
                     agent, including offerings, capabilities, and customers.

        Returns:
            A prompt string instructing the LLM to identify and evaluate
            adjacent offering opportunities.
        """
        return f"""\
Analyze the business described below and identify **adjacent product or
service opportunities** -- offerings the business could realistically add
with minimal new capability by leveraging what it already has.

---

### ADJACENCY FRAMEWORK

Evaluate opportunities along five adjacency axes. The more axes an
opportunity scores highly on, the lower the risk and faster the time to
market:

1. **Capability Adjacency**: Can the business deliver this using existing
   skills, expertise, and talent -- or with only minor upskilling?
2. **Customer Adjacency**: Can the business sell this to existing customers
   or to a segment that naturally overlaps with the current base?
3. **Channel Adjacency**: Can the business distribute this through its
   existing sales channels, partnerships, and marketing infrastructure?
4. **Technology / Infrastructure Adjacency**: Can the business build or
   deliver this using existing tools, systems, and operational processes?
5. **Brand Adjacency**: Does the business's brand credibility and
   reputation extend naturally to this new offering?

---

### IDENTIFICATION PROCESS

Work through the following steps:

**Step 1 -- Capability Inventory**
List the core capabilities, skills, and expertise the business already
possesses. Include both explicit offerings and the underlying competencies
that enable them (e.g., "data analysis" underlying a "financial reporting
service").

**Step 2 -- Customer Needs Mapping**
Identify unmet or adjacent needs of the business's existing customers
that are not currently served by the portfolio. Consider:
- What do customers do *before* and *after* engaging with the business?
- What complementary services/products do customers buy from others?
- What problems do customers mention that the business could solve?

**Step 3 -- Opportunity Generation**
Propose **5-7 adjacent opportunities** that score highly on multiple
adjacency axes. Prioritise those that require the least new capability.

---

### OUTPUT FORMAT

For each opportunity, produce a block structured exactly as follows:

## ADJACENCY_START
**Opportunity**: [Concise name for the new offering]
**Type**: [Product / Service / Hybrid]
**Description**: [2-3 sentence description of what this offering would deliver]

**Adjacency Scores** (High / Medium / Low):
| Axis                  | Score  | Reasoning                              |
|-----------------------|--------|----------------------------------------|
| Capability Adjacency  | [H/M/L]| [Why this score]                       |
| Customer Adjacency    | [H/M/L]| [Why this score]                       |
| Channel Adjacency     | [H/M/L]| [Why this score]                       |
| Technology Adjacency  | [H/M/L]| [Why this score]                       |
| Brand Adjacency       | [H/M/L]| [Why this score]                       |

**Overall Adjacency Fit**: [Strong / Moderate / Stretch]

**Leverages**: [Which specific existing offering, skill, or asset it builds on]
**Target Segment**: [Who would buy this]
**Estimated Effort to Launch**: [Quick Win / Short-Term / Medium-Term]
**Revenue Potential**: [Low / Medium / High] -- with brief justification
**Key Risks / Prerequisites**:
- [Risk or prerequisite 1]
- [Risk or prerequisite 2]
**Competitive Landscape**: [Who else offers this; how differentiated would
the business be]
## ADJACENCY_END

---

After listing all opportunities, provide an **Adjacency Strategy Summary**:

1. **Top 3 Recommendations** -- The three most promising opportunities
   ranked by a combination of adjacency fit, revenue potential, and
   effort to launch.
2. **Sequencing** -- Recommended order of pursuit and why.
3. **Capability Gaps** -- Any minor capability investments needed to
   unlock the best opportunities.
4. **Quick Test Ideas** -- For each top recommendation, a lightweight
   way to validate demand before committing (e.g., a landing page test,
   pilot with one client, presale offer).
5. **Cannibalisation Risk** -- Whether any new offering could draw revenue
   away from an existing offering, and how to mitigate.

Be specific and ground all opportunities in the business's actual context.
Do not suggest generic ideas -- every opportunity must clearly trace back
to an existing capability, customer relationship, or asset.

---

BUSINESS CONTEXT:
{context}
"""
