# AI Research Agent

A single CrewAI agent that searches the web and writes a report.
Built with CrewAI, Groq (`openai/gpt-oss-120b`), DDGS search and Streamlit.

## Deploy
1. Upload these files to GitHub.
2. On https://share.streamlit.io create an app with main file `app.py`.
3. In Advanced settings choose Python 3.12 and add the secret:
   `GROQ_API_KEY = "your_key"`
