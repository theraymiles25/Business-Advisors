"""Business Overview Agent -- the foundation agent for the Business Advisors suite.

Usage::

    from agents.business_overview import BusinessOverviewAgent

    agent = BusinessOverviewAgent()
    report = agent.run(business_profile)
"""

from agents.business_overview.agent import BusinessOverviewAgent

__all__ = ["BusinessOverviewAgent"]
