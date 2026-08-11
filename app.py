import streamlit as st
from pipeline import run_research


st.set_page_config(
    page_title="Multi-Agent Research System",
    page_icon="🔎",
    layout="wide"
)


st.title("🔎 Multi-Agent Research System")
st.write(
    "Enter a topic and let multiple AI agents research, analyze, "
    "write, and review the answer."
)


topic = st.text_input(
    "Research Topic",
    placeholder="Example: Impact of AI on software development"
)


if st.button("🚀 Start Research"):

    if not topic.strip():
        st.warning("Please enter a research topic.")

    else:

        with st.spinner("🤖 AI agents are researching your topic..."):

            result = run_research(topic)

        st.success("Research completed!")


        # Final Report
        st.header("📄 Final Research Report")

        st.markdown(result["report"])


        # Critic Review
        st.header("🧐 Critic Review")

        st.markdown(result["critique"])


        # Sources
        st.header("🔗 Sources")

        for i, source in enumerate(result["sources"], 1):

            st.markdown(
                f"**{i}. [{source['title']}]({source['url']})**"
            )