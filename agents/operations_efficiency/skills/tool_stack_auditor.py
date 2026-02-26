"""Tool Stack Auditor Skill.

Audits the business's software and tool ecosystem for overlap, gaps,
cost efficiency, integration quality, and consolidation opportunities.
"""

from __future__ import annotations


class ToolStackAuditor:
    """Audits software/tools for overlap, gaps, cost, and integration issues."""

    SKILL_NAME = "tool_stack_auditor"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for auditing the tool/software stack.

        Args:
            context: Formatted business and financial profile text from the
                     agent, including tools_and_software data when available.

        Returns:
            A prompt string instructing the LLM to produce a full audit of
            the business's technology and tool ecosystem.
        """
        return f"""\
Using the business information below, conduct a comprehensive
**Tool & Software Stack Audit**.  Where the tool list is not explicitly
provided, infer the likely stack from the business type, size, industry,
and operational context.

---

## TOOL_STACK_AUDIT

### Current Tool Inventory

| Tool/Software | Category | Primary Use | Users | Est. Monthly Cost | Est. Annual Cost | Contract Status |
|---------------|----------|-------------|-------|-------------------|------------------|-----------------|
| ...           | ...      | ...         | ...   | ...               | ...              | ...             |

**Categories:** CRM, Project Management, Communication, Accounting/Finance,
Marketing, File Storage, Design, Development, Analytics, Customer Support,
HR/Payroll, Scheduling, Automation, Security, Other.

### Total Stack Cost Summary

- **Monthly total:** $X
- **Annual total:** $X
- **Per-employee monthly cost:** $X
- **Software cost as % of revenue:** X%
- **Industry benchmark comparison:** Above / At / Below average

---

### Overlap & Redundancy Analysis

| Overlap Area | Tools Involved | Functional Overlap | Recommendation | Potential Savings |
|-------------|----------------|-------------------|----------------|-------------------|
| ...         | ...            | ...               | Consolidate / Keep both / Replace | $X/yr |

Flag tools that:
- Serve the same function (true redundancy)
- Have overlapping features only partially used
- Could be replaced by a feature in an existing tool

---

### Gap Analysis

| Need / Capability | Current State | Impact of Gap | Recommended Solution | Est. Cost |
|-------------------|---------------|---------------|---------------------|-----------|
| ...               | Missing / Workaround / Inadequate | ... | ...     | ...       |

Evaluate gaps in:
- Automation and workflow orchestration
- Data integration and syncing
- Reporting and analytics
- Customer communication
- Internal collaboration
- Security and compliance

---

### Integration Assessment

| Integration Pair | Current State | Data Flow | Risk Level | Recommendation |
|-----------------|---------------|-----------|------------|----------------|
| Tool A <-> Tool B | Connected / Manual / None | ... | ... | ...     |

Identify:
- Tools that should share data but don't
- Manual data transfer between systems (copy-paste workflows)
- Integration fragility (custom integrations that break)
- Single-point-of-failure tools

---

### Consolidation Roadmap

Propose a phased plan to optimise the stack:

**Phase 1 -- Quick Wins (1-4 weeks)**
- Tools to cancel immediately (unused or redundant)
- Free-tier downgrades for underutilised tools
- Expected savings: $X/year

**Phase 2 -- Consolidation (1-3 months)**
- Tool replacements that reduce count and cost
- Integration improvements
- Expected savings: $X/year

**Phase 3 -- Strategic Upgrades (3-6 months)**
- New tools to fill critical gaps
- Platform migrations for long-term efficiency
- Expected net investment / savings

---

### Security & Reliability Notes

- Tools with known security concerns
- Single points of failure in the stack
- Backup and disaster recovery coverage
- Data portability considerations (vendor lock-in risk)

---

BUSINESS CONTEXT:
{context}
"""
