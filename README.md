# 🤖 Intelligent Code Reviewer & Explainer

An autonomous AI-powered gatekeeper built using Python, the Google GenAI SDK, and Streamlit. This utility acts as a cold, analytical Senior QA Engineer that ingests raw source files, flags logic anomalies/bugs, and returns formatted, syntax-highlighted refactored code blocks.

## 🚀 Features
- **Payload Capture:** Streams local source files safely with full white-space preservation.
- **Deterministic Auditing:** Enforces strict Markdown schemas (`## BUG_REPORT` & `## REFACTORED_CODE`).
- **Dual Interface:** Accessible via a Rich terminal console CLI tool or a modern interactive Streamlit Web UI.

## 🛠️ Setup Instructions
1. Clone the repository.
2. Install dependencies: `pip install google-genai rich streamlit python-dotenv`
3. Create a `.env` file and append your `GEMINI_API_KEY`.
4. Run the Web Dashboard: `streamlit run app.py`
