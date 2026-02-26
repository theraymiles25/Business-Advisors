import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = Path(os.getenv("OUTPUT_DIR", BASE_DIR / "output" / "clients"))
TEMPLATES_DIR = BASE_DIR / "templates"

ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "")
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")
GITHUB_REPO = os.getenv("GITHUB_REPO", "")
DEFAULT_MODEL = os.getenv("DEFAULT_MODEL", "claude-sonnet-4-6")
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "8192"))

AGENT_EXECUTION_ORDER = [
    "business_overview",
    "financial_health",
    "customer_intelligence",
    "competitive_analysis",
    "talent_team",
    "sop",
    "operations_efficiency",
    "product_service_development",
    "revenue_model",
    "sales_marketing",
    "scaling",
    "risk_compliance",
    "strategic_synthesis",
]

TIER_1 = ["business_overview"]
TIER_2 = ["financial_health"]
TIER_3 = [
    "customer_intelligence",
    "competitive_analysis",
    "talent_team",
    "sop",
    "operations_efficiency",
    "product_service_development",
    "revenue_model",
    "sales_marketing",
    "scaling",
    "risk_compliance",
]
TIER_4 = ["strategic_synthesis"]
