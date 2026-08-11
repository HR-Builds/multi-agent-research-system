import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()


def researcher_agent(topic: str, search_results: list):
    """
    Analyze web search results and extract useful research findings.
    """

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError("GROQ_API_KEY is missing from .env")

    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0
    )

    sources_text = ""

    for result in search_results:
        sources_text += f"""
TITLE: {result['title']}
URL: {result['url']}
CONTENT:
{result['content']}

-----------------------------------
"""

    prompt = f"""
You are an expert research analyst.

Research Topic:
{topic}

Below are web search results collected from multiple sources:

{sources_text}

Analyze these sources and produce reliable research findings.

Your response should include:

1. Key facts
2. Important findings
3. Different perspectives if present
4. Useful statistics or evidence
5. Potential limitations or uncertainties

Only use information supported by the provided sources.
Do not invent facts.
"""

    response = llm.invoke(prompt)

    return response.content