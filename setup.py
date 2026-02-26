from setuptools import setup, find_packages

setup(
    name="business-advisors",
    version="1.0.0",
    description="AI-powered Business Intelligence Advisor Agents Suite",
    author="Miles Media",
    packages=find_packages(),
    python_requires=">=3.11",
    install_requires=[
        "anthropic>=0.40.0",
        "pydantic>=2.0.0",
        "jinja2>=3.1.0",
        "markdown>=3.5.0",
        "weasyprint>=60.0",
        "matplotlib>=3.8.0",
        "python-dotenv>=1.0.0",
        "PyGithub>=2.1.0",
        "rich>=13.0.0",
        "click>=8.1.0",
        "aiohttp>=3.9.0",
    ],
    entry_points={
        "console_scripts": [
            "business-advisors=main:cli",
        ],
    },
)
