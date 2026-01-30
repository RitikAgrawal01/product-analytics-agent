# Agentic AI Assistant for Product Analytics 🚀

An autonomous AI agent built with **LangChain** that transforms natural language into actionable product insights.

## Features
- **Natural Language Querying:** Ask questions like "Which products are low on stock?"
- **Dynamic Tool Use:** The agent decides whether to query the catalog or analyze trends.
- **Automated Summaries:** Generates concise analytical reports from structured CSV/SQL data.

## Tech Stack
- **Framework:** LangChain
- **LLM:** OpenAI GPT-4
- **Data Handling:** Pandas / Python
- **Environment:** Python 3.9+

## Setup
1. Clone the repo.
2. Install dependencies: `pip install -r requirements.txt`
3. Add your `OPENAI_API_KEY` to a `.env` file.
4. Run the app: `python app.py`