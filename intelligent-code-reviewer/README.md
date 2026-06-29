# Intelligent Code Reviewer

An AI-assisted code review tool that sends source files to Gemini, validates the response structure, and presents the result either in a Streamlit app or in the terminal.

## Features

- Upload a source file in the Streamlit UI and get an automated review.
- Run the CLI reviewer directly against a local file.
- Enforce a strict response format with `BUG_REPORT` and `REFACTORED_CODE` sections.
- Use a local `.env` file for API credentials.

## Project Files

- `app.py` - Streamlit web interface for uploading and reviewing code.
- `reviewer.py` - Command-line reviewer that prints the analysis in the terminal.
- `analytics_tracker.js` - JavaScript sample utility in the workspace.
- `buggy_sample.py` - Example Python file used for review/testing.

## Requirements

- Python 3.10 or newer
- A Gemini API key available as `GEMINI_API_KEY` in your environment or `.env` file

## Setup

1. Create and activate a virtual environment.
2. Install the dependencies used by the app:

```bash
pip install streamlit python-dotenv google-genai rich
```

3. Create a `.env` file in the project root with your API key:

```env
GEMINI_API_KEY=your_api_key_here
```

## Run the Streamlit App

```bash
streamlit run app.py
```

## Run the CLI Reviewer

```bash
python reviewer.py buggy_sample.py
```

## Notes

- The app expects the model response to include both `## BUG_REPORT` and `## REFACTORED_CODE`.
- If you add new generated files, keep secrets and local environments out of version control by extending `.gitignore` as needed.
