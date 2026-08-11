from tools.web_search import search_web


def search_agent(topic: str):
    """
    Search the web for information about the research topic.
    """

    results = search_web(topic)

    formatted_results = []

    for result in results:
        formatted_results.append({
            "title": result["title"],
            "url": result["url"],
            "content": result["content"]
        })

    return formatted_results