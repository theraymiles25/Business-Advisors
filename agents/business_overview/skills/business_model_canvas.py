"""Business Model Canvas Skill.

Fills out all nine blocks of the Osterwalder Business Model Canvas,
providing a complete picture of how the business creates, delivers,
and captures value.
"""

from __future__ import annotations


class BusinessModelCanvas:
    """Generates a complete Business Model Canvas for the business."""

    SKILL_NAME = "business_model_canvas"

    # The nine standard BMC blocks, in strategic reading order.
    BMC_BLOCKS = [
        "Customer Segments",
        "Value Propositions",
        "Channels",
        "Customer Relationships",
        "Revenue Streams",
        "Key Resources",
        "Key Activities",
        "Key Partnerships",
        "Cost Structure",
    ]

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt to fill out the Business Model Canvas.

        Args:
            context: Formatted business profile text from the agent.

        Returns:
            A prompt string instructing the LLM to produce all nine BMC blocks
            plus a strategic assessment.
        """
        return f"""\
Using the business information below, fill out a complete
**Business Model Canvas** (Osterwalder framework). Provide substantive
detail for all nine blocks -- do not leave any block thin or generic.

---

### 1. CUSTOMER SEGMENTS
- Who are the most important customers?
- List each distinct segment with a brief profile.
- Classify the market type: mass market, niche market, segmented,
  diversified, or multi-sided platform.
- Estimate the relative importance of each segment (primary / secondary).

### 2. VALUE PROPOSITIONS
- What value do we deliver to the customer?
- Which customer problems are we solving?
- Which customer needs are we satisfying?
- For each segment, map the specific value proposition(s).
- Identify the type of value: newness, performance, customization,
  "getting the job done", design, brand/status, price, cost reduction,
  risk reduction, accessibility, convenience/usability.

### 3. CHANNELS
- Through which channels do customer segments want to be reached?
- How are we reaching them now?
- Map the full customer journey phases: awareness, evaluation, purchase,
  delivery, after-sales.
- Classify each channel: owned vs partner, direct vs indirect.

### 4. CUSTOMER RELATIONSHIPS
- What type of relationship does each segment expect?
- Which have we established?
- Categories: dedicated personal assistance, self-service, automated
  services, communities, co-creation.
- How do these relationships support acquisition, retention, and upselling?

### 5. REVENUE STREAMS
- For what value are customers willing to pay?
- How do they currently pay? How would they prefer to pay?
- Revenue types: asset sale, usage fee, subscription, lending/renting,
  licensing, brokerage, advertising.
- Pricing mechanisms: fixed (list price, feature-dependent, segment-dependent,
  volume-dependent) vs dynamic (negotiation, yield management, real-time,
  auction).

### 6. KEY RESOURCES
- What key resources does the value proposition require?
- Categorize: physical, intellectual (patents, IP, data), human, financial.
- Which resources are owned vs leased vs acquired from partners?
- Identify any resource constraints or single points of failure.

### 7. KEY ACTIVITIES
- What key activities does the value proposition require?
- Categorize: production, problem-solving, platform/network management.
- Which activities are core (must stay in-house) vs non-core (can outsource)?
- Identify any bottleneck activities.

### 8. KEY PARTNERSHIPS
- Who are the key partners and suppliers?
- Which key resources come from partners?
- Which key activities do partners perform?
- Partnership motivations: optimization/scale, reduction of risk/uncertainty,
  acquisition of resources/activities.
- Classify: strategic alliances, co-opetition, joint ventures, supplier
  relationships.

### 9. COST STRUCTURE
- What are the most important costs inherent in the business model?
- Is the business more cost-driven or value-driven?
- Fixed vs variable cost breakdown.
- Economies of scale or scope that apply.
- Key cost drivers and levers for optimization.

---

### CANVAS ASSESSMENT

After completing all nine blocks, provide:

1. **Internal Consistency** -- Do the blocks reinforce each other, or are
   there misalignments (e.g., value proposition not matched by channels)?
2. **Scalability** -- Which blocks would need to change to 2x or 10x
   the business?
3. **Vulnerability** -- Which blocks represent the greatest risk
   (single-point-of-failure resources, channel dependency, etc.)?
4. **Evolution Opportunities** -- Suggest one or two business model
   pivots or extensions that the canvas reveals.

Format your response with clear markdown headers for each block.

---

BUSINESS CONTEXT:
{context}
"""
