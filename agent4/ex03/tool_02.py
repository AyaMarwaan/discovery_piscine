"""
tool_02.py
----------
Parent Progress Update Writer (Agentic 4x0 - Make It Yours)
"""

import html as html_lib
import json
import os
import re
import sys
import urllib.error
import urllib.request

# ============================================================
# Configuration
# ============================================================

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE = 0.4
MAX_TOKENS = 800

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE = os.path.join(SCRIPT_DIR, "dashboard", "index.html")
TOOL_SECTION = "TOOL_02_OUTPUT"


# ============================================================
# Load .env & Validate API key
# ============================================================

def load_env() -> None:
    parent_dir = os.path.dirname(SCRIPT_DIR)
    candidates = [
        os.path.join(SCRIPT_DIR, ".env"),
        os.path.join(parent_dir, ".env"),
    ]
    filepath = next((c for c in candidates if os.path.exists(c)), None)
    if filepath is None:
        print("\n  [ERROR] .env file not found.\n")
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


def get_api_key() -> str:
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print("\n  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.\n")
        sys.exit(1)
    return key


# ============================================================
# Call the AI
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    api_key = get_api_key()
    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user", "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "reasoning_effort": "low",
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "python-urllib/3",
        },
    )

    print("\n  Drafting parent update message...")
    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        print(f"\n  [ERROR] HTTP {e.code}: {e.read().decode('utf-8')}\n")
        sys.exit(1)
    except OSError:
        print("\n  [ERROR] Could not connect to api.groq.com.\n")
        sys.exit(1)


# ============================================================
# Inject output into dashboard
# ============================================================

def inject_into_dashboard(content: str) -> None:
    start_tag = f"<!-- {TOOL_SECTION}_START -->"
    end_tag = f"<!-- {TOOL_SECTION}_END -->"
    if not os.path.exists(HTML_OUTPUT_FILE):
        print(f"\n  [ERROR] '{HTML_OUTPUT_FILE}' not found.\n")
        sys.exit(1)

    with open(HTML_OUTPUT_FILE, "r", encoding="utf-8") as f:
        html = f.read()

    if start_tag not in html or end_tag not in html:
        print(f"\n  [ERROR] Markers '{start_tag}' / '{end_tag}' not found in {HTML_OUTPUT_FILE}.\n")
        sys.exit(1)

    formatted = "\n".join(
        f"                        <p>{html_lib.escape(line.strip())}</p>"
        for line in content.split("\n")
        if line.strip()
    )
    replacement = f"{start_tag}\n{formatted}\n                        {end_tag}"
    new_html = re.sub(
        rf"{re.escape(start_tag)}.*?{re.escape(end_tag)}",
        replacement,
        html,
        flags=re.DOTALL,
    )
    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(new_html)
    print(f"  Output injected into '{HTML_OUTPUT_FILE}'.\n")


# ============================================================
# Prompts & Run
# ============================================================

SYSTEM_PROMPT = """
You are a helpful assistant for a robotics coach writing short WhatsApp progress updates to students' parents.

Rules:
- Write 4 to 6 short, clear lines ready to paste into WhatsApp.
- Tone: warm, respectful, supportive, and professional.
- Only use facts explicitly provided in the input. Never invent grades, dates, or behaviors.
- Respond in the same language as the input (Arabic or English).
- Plain text only: no Markdown bold (**), no hashtags (#), no bracketed placeholders.
"""

if __name__ == "__main__":
    load_env()
    print("\n=== Parent Progress Update Writer (Tool 02) ===")
    user_input = input("Enter student name, topic, strength, area to improve, and optional note: ").strip()
    if not user_input:
        print("  [ERROR] Input cannot be empty.")
        sys.exit(1)

    user_prompt = f"Write a parent update message using only these details:\n{user_input}"
    result = call_ai(SYSTEM_PROMPT, user_prompt)
    print("\n" + result + "\n")
    inject_into_dashboard(result)
