from agents.search_agent import search_agent
from agents.researcher_agent import researcher_agent
from agents.writer_agent import writer_agent
from agents.critic_agent import critic_agent


def run_research(topic: str):
    """
    Run the complete multi-agent research workflow.
    """

    # Step 1: Search the web
    search_results = search_agent(topic)

    # Step 2: Analyze the search results
    research = researcher_agent(topic, search_results)

    # Step 3: Write the research report
    report = writer_agent(topic, research)

    # Step 4: Critic reviews the report
    critique = critic_agent(topic, research, report)

    return {
        "topic": topic,
        "sources": search_results,
        "research": research,
        "report": report,
        "critique": critique
    }