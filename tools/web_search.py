import os
from dotenv import load_dotenv
from tavily import TavilyClient

load_dotenv()

tavily_api_key = os.getenv("TAVILY_API_KEY")

if not tavily_api_key:
    raise ValueError("TAVILY_API_KEY is missing from .env")

tavily_client = TavilyClient(api_key=tavily_api_key)


def search_web(query: str):
    """
    Search the web using Tavily and return relevant results.
    """

    response = tavily_client.search(
        query=query,
        search_depth="advanced",
        max_results=5
    )

    return response["results"]