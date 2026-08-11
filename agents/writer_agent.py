import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def writer_agent(topic: str, research: str):
    """
    Turn research findings into a well-structured research report.
    """

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY is missing from .env")

    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0.3
    )

    prompt = f"""
You are an expert research report writer.

Research Topic:
{topic}

Research Findings:
{research}

Using the research findings above, write a clear and professional
research report.

Use this structure:

# {topic}

## Introduction
Explain the topic and why it is important.

## Key Findings
Present the most important findings from the research.

## Detailed Analysis
Explain the findings in more detail.

## Benefits and Opportunities
Discuss important benefits or opportunities.

## Challenges and Limitations
Discuss challenges, risks, and limitations.

## Conclusion
Give a concise conclusion based only on the research.

Important rules:
- Use only information supported by the research findings.
- Do not invent statistics or facts.
- Keep the report informative and easy to understand.
- Use clear paragraphs and bullet points where appropriate.
"""

    response = llm.invoke(prompt)

    return response.content