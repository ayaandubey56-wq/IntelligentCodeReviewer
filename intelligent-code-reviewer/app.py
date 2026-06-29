import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

# Load environment variables from your secret .env file
load_dotenv()

# Define the strict system behavior rules
SYSTEM_INSTRUCTION = """
You are a cold, analytical Senior Code Quality Assurance Engineer.
You only output valid code blocks and direct bullet points.
Do not write friendly greetings, conversational filler, or introductions.

Your output MUST strictly follow this Markdown schema layout:

## BUG_REPORT
• Contain only direct, concise bullet points detailing syntax anomalies, logical vulnerabilities, and performance bugs.

## REFACTORED_CODE
• Contain only a single, valid Markdown-fenced code block containing the corrected, compilable code.
"""

def analyze_code_with_llm(raw_code: str, file_extension: str) -> str:
    """Sends the code to the Gemini Semantic Reasoning Client."""
    client = genai.Client()
    prompt = f"Analyze the following raw source code file (Type: {file_extension}):\n\n{raw_code}"
    
    try:
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config={
                'system_instruction': SYSTEM_INSTRUCTION,
                'temperature': 0.0,
            }
        )
        return response.text
    except Exception as e:
        st.error(f"API Error: Failed to communicate with GenAI pipeline. {e}")
        return ""

def validate_structured_output(response_text: str) -> bool:
    """Verifies the exact presence of required response headers."""
    return "## BUG_REPORT" in response_text and "## REFACTORED_CODE" in response_text


# --- STREAMLIT WEB INTERFACE ---

# Set browser page title and layout
st.set_page_config(page_title="AI Code Gatekeeper", layout="centered")

st.title("🤖 Intelligent Code Reviewer & Explainer")
st.subheader("Upload your script to trigger automated quality assurance analysis.")
st.write("---")

# 1. File Upload UI Component
uploaded_file = st.file_uploader("Choose a source code file", type=["py", "js", "java", "cpp", "ts"])

if uploaded_file is not None:
    # Read the uploaded file payload into a string buffer
    raw_payload = uploaded_file.read().decode("utf-8")
    
    # Extract file extension details
    _, ext = os.path.splitext(uploaded_file.name)
    
    # Display the uploaded file contents inside an expandable preview window
    with st.expander("📄 View Uploaded Code Payload"):
        st.code(raw_payload, language=ext.replace('.', ''))
        
    # 2. Analysis Trigger Button
    if st.button("🚀 Trigger Code Audit"):
        with st.spinner("Executing semantic reasoning engine..."):
            
            # Send payload to backend model pipeline
            raw_response = analyze_code_with_llm(raw_payload, ext)
            
            if raw_response:
                # 3. Output Schema Validation Gatekeeper
                if not validate_structured_output(raw_response):
                    st.error("CRITICAL EXCEPTION: AI model response failed structural gatekeeper validation rules. Rejected.")
                else:
                    st.success("✔ Analysis Validated. Displaying Enterprise Gatekeeper Report:")
                    st.write("---")
                    
                    # 4. Streamlit natively compiles and renders markdown with IDE-quality highlights
                    st.markdown(raw_response)