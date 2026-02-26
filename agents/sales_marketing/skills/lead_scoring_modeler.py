"""Lead Scoring Modeler Skill.

Builds a lead scoring framework with demographic, firmographic, and
behavioral criteria, score thresholds, routing rules, and re-engagement
triggers.
"""

from __future__ import annotations


class LeadScoringModeler:
    """Designs a complete lead scoring framework tailored to the business."""

    SKILL_NAME = "lead_scoring_modeler"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for lead scoring model design.

        Args:
            context: Formatted business and financial profile text
                from the agent.

        Returns:
            A prompt string instructing the LLM to produce a full
            lead scoring framework.
        """
        return f"""\
Analyze the following business information and design a comprehensive
**Lead Scoring Framework** tailored to this business's sales process,
customer segments, and growth stage.

---

## SCORING_MODEL_OVERVIEW

1. **Model Type** -- Recommend the most appropriate model for this
   business: points-based, predictive, or hybrid. Explain why.
2. **Total Point Scale** -- Define the scoring range (e.g., 0-100)
   and the rationale for the scale.
3. **Score Categories** -- How total points are distributed:
   - Demographic / Firmographic fit: X% of total points.
   - Behavioral engagement: X% of total points.
   - Negative scoring / decay: explanation of point deductions.

---

## DEMOGRAPHIC_FIRMOGRAPHIC_SCORING

Define scoring criteria based on who the lead is. For EACH criterion:

| Criterion | Values | Points | Rationale |
|-----------|--------|--------|-----------|
| e.g., Company Size | 1-10: +5, 11-50: +10, 51-200: +15, 200+: +8 | Max 15 | Core ICP is 11-200 employees |

Include criteria relevant to this business such as:
- Job title / seniority level.
- Company size (employees or revenue).
- Industry vertical.
- Geographic location.
- Technology stack (if relevant).
- Budget authority indicators.
- Company growth stage.

Also include **negative scoring** criteria:
- Attributes that indicate a poor fit (e.g., student email, competitor
  domain, wrong industry) with point deductions.

---

## BEHAVIORAL_SCORING

Define scoring criteria based on what the lead does. For EACH action:

| Action | Points | Decay Rule | Rationale |
|--------|--------|------------|-----------|
| e.g., Visits pricing page | +10 | -2/week after 14 days | High purchase intent signal |

Include actions such as:
- Website visits (specific pages: pricing, case studies, features).
- Content downloads (whitepapers, guides, templates).
- Email engagement (opens, clicks, replies).
- Webinar / event attendance.
- Demo or trial requests.
- Social media engagement.
- Form submissions.
- Return visits and frequency.
- Time spent on site / specific pages.
- Sales email responses.
- Referral from existing customer.

Include **negative behavioral signals**:
- Unsubscribes, bounce-backs, extended inactivity, support-only visits.

---

## SCORE_THRESHOLDS

Define clear categories with score ranges and next actions:

| Category | Score Range | Definition | Next Action |
|----------|------------|------------|-------------|
| Cold Lead | 0-X | ... | ... |
| Warm Lead | X-Y | ... | ... |
| MQL (Marketing Qualified Lead) | Y-Z | ... | ... |
| SQL (Sales Qualified Lead) | Z-W | ... | ... |
| Sales-Ready | W-100 | ... | ... |

For each threshold:
1. The score range.
2. A clear definition of what this lead looks like.
3. The specific next action or workflow triggered.
4. The responsible team member or role.

---

## LEAD_ROUTING_RULES

1. **Assignment Logic** -- How leads are assigned to sales team members
   based on score, segment, geography, or deal size.
2. **Response SLAs** -- Maximum response time by lead category:
   - Sales-Ready: within X hours.
   - SQL: within X hours.
   - MQL: within X hours.
3. **Escalation Rules** -- When and how leads escalate if SLAs are
   missed.
4. **Round-Robin vs. Territory** -- Recommended routing method and
   rationale.

---

## RE_ENGAGEMENT_TRIGGERS

Define triggers for leads that go cold or stall:

1. **Inactivity Threshold** -- After how many days of no engagement a
   lead is considered cold.
2. **Score Decay Rules** -- How quickly behavioral scores decrease over
   time and the decay formula.
3. **Re-engagement Sequences** -- For each lead category, recommend a
   re-engagement workflow:
   - Trigger condition.
   - Sequence steps (email, retargeting, direct outreach).
   - Messaging approach.
   - Exit criteria (when to stop and archive).
4. **Win-Back Campaigns** -- Tactics for re-engaging leads who were
   once active but have gone completely dormant.

---

## IMPLEMENTATION_GUIDE

1. **Recommended Tools** -- CRM and marketing automation platforms
   that support this scoring model, with pros/cons for the business's
   size and budget.
2. **Data Requirements** -- What data the business needs to collect
   to power the scoring model.
3. **Rollout Plan** -- Step-by-step implementation in 3 phases:
   - Phase 1: Manual scoring with spreadsheet (Week 1-2).
   - Phase 2: Basic automation in CRM (Week 3-4).
   - Phase 3: Full automation with feedback loops (Month 2-3).
4. **Calibration Cadence** -- How often to review and adjust scoring
   weights based on actual conversion data (recommend monthly for the
   first quarter, then quarterly).
5. **Success Metrics** -- KPIs to measure whether the scoring model
   is working (e.g., MQL-to-SQL conversion rate, sales cycle length,
   lead response time).

Format your response with clear markdown headers using ## markers.

---

BUSINESS CONTEXT:
{context}
"""
