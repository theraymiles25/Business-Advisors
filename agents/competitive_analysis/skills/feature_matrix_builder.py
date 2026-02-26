"""Feature Matrix Builder Skill.

Constructs side-by-side comparison matrices that map the client's
capabilities against competitors across key feature and service
dimensions.
"""

from __future__ import annotations


class FeatureMatrixBuilder:
    """Builds structured feature-comparison matrices.

    The matrices compare the client's product/service capabilities against
    identified competitors, highlighting parity, advantages, and gaps.
    Output uses ``## SECTION_NAME`` markers for downstream parsing.
    """

    def get_prompt(self, context: str) -> str:
        """Return a focused prompt for feature-matrix generation.

        Parameters
        ----------
        context:
            Pre-formatted string containing the business profile (including
            offerings), competitor profiles, and any prior-agent findings
            relevant to feature comparison.

        Returns
        -------
        str
            The complete prompt to send to the LLM.
        """
        return (
            "You are a competitive-intelligence analyst specializing in "
            "product and service benchmarking.\n\n"
            "Using the context below, build one or more side-by-side "
            "feature-comparison matrices that show where the client stands "
            "relative to competitors.\n\n"
            f"{context}\n\n"
            "Produce the following sections:\n\n"
            "## FEATURE_MATRIX\n"
            "Create a Markdown table with the following structure:\n"
            "- **Rows:** Key features, capabilities, or service attributes "
            "that matter to buyers in this market. Include at least 10-15 "
            "dimensions. Group them into logical categories (e.g., Core "
            "Features, Support & Service, Technology, Integrations, etc.).\n"
            "- **Columns:** The client plus each major competitor.\n"
            "- **Cell Values:** Use a rating system:\n"
            "  - 'Yes' / 'No' for binary capabilities\n"
            "  - 'Strong' / 'Moderate' / 'Weak' / 'N/A' for qualitative "
            "assessments\n"
            "  - Brief descriptive text where a rating alone is insufficient\n\n"
            "If the business has multiple distinct product lines, create a "
            "separate matrix for each.\n\n"
            "## FEATURE_ADVANTAGES\n"
            "Bullet list of features or capabilities where the client has a "
            "clear advantage over the majority of competitors. For each, "
            "explain why it matters to customers.\n\n"
            "## FEATURE_GAPS\n"
            "Bullet list of features or capabilities where the client trails "
            "the majority of competitors. For each, estimate:\n"
            "- Severity (critical / moderate / minor)\n"
            "- Customer impact\n"
            "- Rough effort to close the gap (quick win / moderate / major "
            "investment)\n\n"
            "## PARITY_FEATURES\n"
            "Bullet list of features where the client is on par with "
            "competitors -- these are table-stakes capabilities.\n\n"
            "## FEATURE_MATRIX_SUMMARY\n"
            "A concise paragraph summarising the client's overall feature "
            "position: where they lead, where they lag, and the top 2-3 "
            "feature investments that would have the highest competitive "
            "impact."
        )
