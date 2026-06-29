import os
import sys
from dotenv import load_dotenv
from rich.console import Console
from rich.markdown import Markdown
from google import genai

# Automatically loads the secret API key from your local .env file into memory
load_dotenv()

# Initialize the rich terminal console for IDE-quality styling
console = Console()

# Defined during client initialization to hardcode strict analytical behavior rules [cite: 144]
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

def ingest_file(file_path: str) -> str:
    """
    Phase 1: Input Ingestion Triage.
    Safely opens and streams a local file into a string buffer,
    preserving all whitespace, carriage returns, and indentation formatting perfectly.
    """
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        console.print(f"[bold red]Error:[/] The path '{file_path}' does not point to a valid file. [cite: 93]", style="red")
        console.print("[bold red]Action:[/] Triggering a clean, safe program exit. [cite: 94]", style="red")
        sys.exit(1)
    except PermissionError:
        console.print(f"[bold red]Error:[/] The file '{file_path}' has restricted read permissions. [cite: 96]", style="red")
        console.print("[bold red]Action:[/] Safely rejecting the access attempt to prevent an OS fault. [cite: 97]", style="red")
        sys.exit(1)
    except UnicodeDecodeError:
        console.print(f"[bold red]Error:[/] Unexpected encoding characters detected (possible binary asset). [cite: 99]", style="red")
        console.print("[bold red]Action:[/] Rejecting the current file payload to prevent a parser crash. [cite: 100]", style="red")
        sys.exit(1)

def analyze_code_with_llm(raw_code: str, file_extension: str) -> str:
    """
    Phase 2: Context Orchestration & Execution.
    Initializes the Google GenAI Client and executes the semantic analytical pipeline.
    """
    # Grab the initialized model API client (automatically utilizes GEMINI_API_KEY from environment)
    client = genai.Client()
    
    prompt = f"Analyze the following raw source code file (Type: {file_extension}):\n\n{raw_code}"
    
    try:
        # Calls gemini-2.5-flash using the strict analytical constraint profile [cite: 135]
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            config={
                'system_instruction': SYSTEM_INSTRUCTION,
                'temperature': 0.0,  # Zero temperature forces objective, predictable behavior
            }
        )
        return response.text
    except Exception as e:
        console.print(f"[bold red]API Error:[/] Failed to communicate with the GenAI orchestration engine. {e}")
        sys.exit(1)

def validate_structured_output(response_text: str) -> bool:
    """
    Phase 3: Structured Output Gatekeeper Verification.
    Verifies the exact presence of required headers to ensure malformed reports are dropped.
    """
    has_bug_report = "## BUG_REPORT" in response_text
    has_refactored_code = "## REFACTORED_CODE" in response_text
    
    return has_bug_report and has_refactored_code

def main():
    # Enforce correct CLI usage parameters
    if len(sys.argv) < 2:
        console.print("[bold yellow]Usage:[/] python reviewer.py <path_to_source_file>")
        sys.exit(1)
        
    file_path = sys.argv[1]
    _, ext = os.path.splitext(file_path)
    
    # 1. Local System Stream [cite: 52, 235]
    console.print(f"[bold blue]Step 1:[/] Safely streaming file payload from [cyan]{file_path}[/]... [cite: 236]")
    raw_payload = ingest_file(file_path)
    
    # 2. Context Orchestration via API [cite: 53, 237]
    console.print("[bold blue]Step 2:[/] Pushing raw payload to Semantic Reasoning Client engine... [cite: 238]")
    raw_response = analyze_code_with_llm(raw_payload, ext)
    
    # 3. Output Schema Verification [cite: 146, 239]
    console.print("[bold blue]Step 3:[/] Validating output against strict pipeline structural layout rules... [cite: 240]")
    if not validate_structured_output(raw_response):
        console.print("[bold red]WARNING:[/] Model response failed structural verification. Malformed payload dropped. [cite: 151]", style="red")
        sys.exit(1)
        
    # 4. Rich Color-Mapped Rendering Output [cite: 54, 254]
    console.print("\n[bold green]✔ Payload Verified. Generating Color-Coded Syntax Analysis Engine Report:[/]\n")
    console.print("=" * 70)
    
    # Compiles markdown strings dynamically to color-mapped syntax output directly inside terminal console [cite: 231, 255]
    terminal_report = Markdown(raw_response)
    console.print(terminal_report)
    
    console.print("=" * 70)

if __name__ == "__main__":
    main()