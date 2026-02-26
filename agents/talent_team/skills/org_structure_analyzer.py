"""Org Structure Analyzer Skill.

Maps the current organizational chart, reporting lines, span of control,
and structural design patterns to identify bottlenecks, single points of
failure, and scalability constraints.
"""

from __future__ import annotations


class OrgStructureAnalyzer:
    """Analyzes organizational hierarchy, reporting lines, and span of control."""

    SKILL_NAME = "org_structure_analyzer"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for organizational-structure analysis.

        Args:
            context: Formatted business and team profile text from the agent.

        Returns:
            A prompt string instructing the LLM to produce a structured
            org-chart analysis.
        """
        return f"""\
Analyze the organizational structure of the business described below and
produce a detailed assessment.

## ORG_STRUCTURE_ANALYSIS

Deliver the following sub-sections:

### 1. Current Org Chart
- List every known role/person and their reporting relationship.
- If the org chart must be inferred, state assumptions explicitly.
- Represent the hierarchy in an indented outline format:
  CEO / Owner
    Direct Report A (Title)
      Their reports ...
    Direct Report B (Title)
      ...

### 2. Structure Classification
- Classify the structure: Flat | Hierarchical | Matrix | Hybrid | Founder-led.
- Explain why this classification fits and note any mixed elements.

### 3. Span of Control Analysis
For each manager/leader:
- Number of direct reports.
- Assessment: too narrow (< 3), optimal (3-8), wide (8-12), or excessive (> 12).
- Impact of the current span on decision speed and coaching quality.

### 4. Single Points of Failure
- Identify roles or individuals where departure would critically disrupt
  operations, revenue, or institutional knowledge.
- Rank each by severity (critical / high / medium).

### 5. Structural Bottlenecks
- Identify decision-making bottlenecks caused by the current structure.
- Highlight any layers that add latency without adding value.

### 6. Scalability Assessment
- Evaluate how well the current structure supports the company's growth
  trajectory (next 12-24 months).
- Recommend structural changes needed at key team-size thresholds
  (e.g., 10, 25, 50, 100 employees).

### 7. Recommendations
- Provide 3-5 concrete, prioritized actions to improve the org structure.
- For each, state the expected benefit and implementation effort.

Use specific names and roles from the context wherever possible. Where data
is missing, state what you are assuming and flag the gap.

---

BUSINESS CONTEXT:
{context}
"""
