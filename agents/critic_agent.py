import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def critic_agent(topic: str, research: str, report: str):
    """
    Review the research report for accuracy, completeness,
    clarity, and unsupported claims.
    """

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY is missing from .env")

    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0
    )

    prompt = f"""
You are a strict research report critic.

Research Topic:
{topic}

Original Research Findings:
{research}

Research Report:
{report}

Carefully review the report against the research findings.

Evaluate:

1. Accuracy
2. Completeness
3. Unsupported claims
4. Contradictions
5. Clarity
6. Organization
7. Missing important information

Give your review using this structure:

## Overall Assessment

Give a short assessment of the report.

## Strengths

List what the report did well.

## Issues Found

List any inaccurate, unsupported, unclear, or incomplete information.

## Suggested Improvements

Give specific improvements.

## Final Verdict

State whether the report is:
- Ready
- Needs Minor Improvements
- Needs Major Improvements

Do not invent facts during the review.
Only use the provided research findings and report.
"""

    response = llm.invoke(prompt)

    return response.content