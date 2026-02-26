"""Content Calendar Builder Skill.

Creates a tactical 90-day content and marketing calendar with weekly
themes, content types, distribution channels, CTAs, and key dates.
"""

from __future__ import annotations


class ContentCalendarBuilder:
    """Builds a detailed content and marketing calendar."""

    SKILL_NAME = "content_calendar_builder"

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for content calendar creation.

        Args:
            context: Formatted business and financial profile text
                from the agent.

        Returns:
            A prompt string instructing the LLM to produce a detailed
            90-day content and marketing calendar.
        """
        return f"""\
Analyze the following business information and produce a comprehensive
**90-Day Content & Marketing Calendar**. The calendar should align with
the business's goals, customer segments, and available resources.

---

## CONTENT_STRATEGY

Before building the calendar, establish the strategic foundation:

1. **Content Mission Statement** -- In one sentence, define what the
   business's content will do for its audience (e.g., "Help [audience]
   achieve [outcome] through [content approach]").
2. **Content Pillars** -- 3-5 core topic categories that all content
   will fall under. For each pillar:
   - Pillar name.
   - Why it matters to the audience.
   - How it supports business objectives.
   - Example subtopics (3-4 each).
3. **Content Mix** -- Recommended ratio of content types:
   - Educational / how-to (builds trust).
   - Thought leadership (builds authority).
   - Case studies / social proof (builds credibility).
   - Product / service-focused (drives conversion).
   - Engagement / community (builds loyalty).
4. **Publishing Cadence** -- Recommended frequency per channel based on
   the team's realistic capacity:
   - Blog / long-form articles.
   - Social media posts (per platform).
   - Email newsletters.
   - Video content.
   - Other formats.

---

## MONTHLY_THEMES

Define a unifying theme for each of the three months:

**Month 1: [Theme Name]**
- Strategic focus and rationale.
- Key message for the month.
- Campaign tie-in (if applicable).

**Month 2: [Theme Name]**
- Strategic focus and rationale.
- Key message for the month.
- Campaign tie-in (if applicable).

**Month 3: [Theme Name]**
- Strategic focus and rationale.
- Key message for the month.
- Campaign tie-in (if applicable).

---

## WEEKLY_CALENDAR

For each of the 12 weeks (grouped by month), provide:

**Week N: [Weekly Focus]**

| Day | Content Type | Title / Topic | Channel(s) | Funnel Stage | CTA |
|-----|-------------|---------------|-------------|-------------|-----|
| Mon | ... | ... | ... | ... | ... |
| Tue | ... | ... | ... | ... | ... |
| Wed | ... | ... | ... | ... | ... |
| Thu | ... | ... | ... | ... | ... |
| Fri | ... | ... | ... | ... | ... |

Include at least 3 content activities per week. Specify:
- **Content Type**: Blog post, social post, email, video, infographic,
  case study, webinar, podcast, etc.
- **Title / Topic**: A specific, compelling title or topic description.
- **Channel(s)**: Where the content will be published and distributed.
- **Funnel Stage**: Awareness | Consideration | Decision | Retention.
- **CTA**: The specific call to action (download guide, book demo,
  sign up for newsletter, share post, etc.).

---

## KEY_DATES

List important dates to plan around during the 90-day window:
1. **Industry Events** -- Conferences, trade shows, awareness days
   relevant to the business's industry.
2. **Seasonal Opportunities** -- Holidays, seasonal trends, or
   buying cycles that affect the target audience.
3. **Business Milestones** -- Product launches, anniversaries, or
   company events to leverage.
4. **Content Tentpoles** -- Major content pieces (pillar posts,
   reports, webinars) that other content can reference.

---

## REPURPOSING_STRATEGY

For maximum efficiency, outline how each major content piece can be
repurposed:
1. **Blog Post** -> Social media snippets, email excerpt, infographic,
   short video, etc.
2. **Webinar / Video** -> Blog recap, quote graphics, audiogram,
   email series, etc.
3. **Case Study** -> Social proof snippets, sales deck slide, email
   testimonial, etc.

Provide a specific repurposing workflow the team can follow.

---

## PRODUCTION_WORKFLOW

1. **Content Production Timeline** -- How far in advance each content
   type should be planned, drafted, reviewed, and published.
2. **Roles & Responsibilities** -- Who handles what in the content
   process (even if roles are shared in a small team).
3. **Tools & Templates** -- Recommended tools for content planning,
   creation, scheduling, and analytics.
4. **Quality Checklist** -- A 5-7 item checklist to run before
   publishing any content piece.

---

## MEASUREMENT_FRAMEWORK

1. **Content KPIs** -- Metrics to track per content type and channel.
2. **Monthly Review Cadence** -- What to measure weekly vs monthly.
3. **Content Scoring** -- A simple rubric for evaluating which content
   to continue, improve, or retire.

Format your response with clear markdown headers using ## markers.

---

BUSINESS CONTEXT:
{context}
"""
