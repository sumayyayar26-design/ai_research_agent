"""Streamlit user interface."""
import streamlit as st

from research_agent import run_research

st.set_page_config(page_title="AI Research Agent", page_icon="🔎")
st.title("🔎 AI Research Agent")
st.write("Enter a topic and get a research report with sources.")


def get_api_key() -> str:
    """Read the key from Streamlit secrets, or ask for it in the sidebar."""
    try:
        return st.secrets["GROQ_API_KEY"]
    except (KeyError, FileNotFoundError):
        return st.sidebar.text_input("Groq API key", type="password")


api_key = get_api_key()
topic = st.text_input("Research topic", placeholder="e.g. Solar energy in Pakistan")

if st.button("Write report", type="primary"):
    if not api_key:
        st.error("Add your Groq API key first.")
    elif not topic.strip():
        st.warning("Please enter a topic.")
    else:
        st.session_state.pop("report", None)
        try:
            with st.spinner("Researching. This can take a minute or two..."):
                st.session_state["report"] = run_research(topic.strip(), api_key)
        except Exception as error:
            if "rate" in str(error).lower():
                st.error("Groq's rate limit was reached. Wait a minute and try again.")
            else:
                st.error(f"Something went wrong: {error}")

# Saved in session_state so the report stays on screen after reruns
if "report" in st.session_state:
    st.markdown(st.session_state["report"])
    st.download_button(
        "Download report",
        st.session_state["report"],
        file_name="research_report.md",
        mime="text/markdown",
    )
