"""
app.py — Email Thread Summarization Prototype
HW2 | Generative AI

Uses Google Gemini API (Google AI Studio).
API key is stored in .env and never committed to version control.

Usage:
    python app.py                          # runs with built-in demo thread
    python app.py --input thread.txt       # reads email thread from a file
    python app.py --output summary.txt     # saves output to a file
    python app.py --tone formal            # configures summary tone (formal / concise / detailed)
    python app.py --input thread.txt --output summary.txt --tone concise
"""

import argparse
import os
import sys
from datetime import datetime

from dotenv import load_dotenv
from google import genai
from google.genai import types

# ─────────────────────────────────────────────
# LOAD API KEY FROM .env FILE
# ─────────────────────────────────────────────

load_dotenv()  # reads .env from the current working directory

# ─────────────────────────────────────────────
# CONFIGURABLE SYSTEM PROMPT (tone variants)
# ─────────────────────────────────────────────

SYSTEM_PROMPTS = {
    "formal": """You are a professional executive assistant specializing in email summarization.
Your job is to read multi-message email threads and produce a clear, structured summary.

Always respond in the following format:

## Subject
[Thread subject or inferred topic]

## Key Discussion Points
[Bullet list of main topics discussed]

## Decisions Made
[Bullet list of confirmed decisions, or "None" if none were made]

## Open Issues / Unresolved Questions
[Bullet list of open items, or "None" if fully resolved]

## Next Steps / Action Items
[Bullet list with owner names if mentioned, or "None" if no actions identified]

## Status
[One of: Resolved | Ongoing | Pending Decision | Informational Only]

Rules:
- Do not invent facts not present in the thread.
- Strip out quoted/forwarded repetition.
- If no meaningful content exists, say so explicitly.
- If the thread contains non-English text, incorporate its meaning into the English summary.""",

    "concise": """You are a fast, no-fluff email summarizer.
Summarize the email thread in plain bullet points under these headers:
## Summary, ## Decisions, ## Action Items, ## Status
Be brief. One line per bullet. No invented details.""",

    "detailed": """You are a thorough analyst summarizing email threads for audit and documentation purposes.
Provide a detailed structured summary using these sections:
## Subject, ## Participants, ## Timeline of Key Events,
## Key Discussion Points, ## Decisions Made,
## Open Issues / Unresolved Questions, ## Next Steps / Action Items, ## Status
Include participant names and dates where mentioned. Flag any ambiguity clearly."""
}

# ─────────────────────────────────────────────
# BUILT-IN DEMO THREAD (Case 1 from eval_set)
# ─────────────────────────────────────────────

DEMO_THREAD = """From: Sarah Chen <s.chen@acmecorp.com>
To: Project Team <project-team@acmecorp.com>
Date: Mon, Mar 10, 2025, 9:02 AM
Subject: Project Atlas — Kickoff Planning

Hi team,

I'd like to schedule our kickoff meeting for the Atlas project. Can everyone share their availability for next week? I'm thinking Tuesday or Thursday afternoon.

Best,
Sarah

---

From: James Okafor <j.okafor@acmecorp.com>
To: Project Team <project-team@acmecorp.com>
Date: Mon, Mar 10, 2025, 10:15 AM

Tuesday works for me, preferably after 2pm. I'll have the requirements doc ready to share by then.

---

From: Liu Wei <l.wei@acmecorp.com>
To: Project Team <project-team@acmecorp.com>
Date: Mon, Mar 10, 2025, 11:30 AM

Thursday is better for me — I have a conflict Tuesday morning, but actually any time Thursday works. Also, do we need to loop in the design team for the kickoff?

---

From: Sarah Chen <s.chen@acmecorp.com>
To: Project Team <project-team@acmecorp.com>
Date: Mon, Mar 10, 2025, 2:47 PM

Good point, Liu. Let's do Thursday at 2pm. I'll send a calendar invite. And yes, let's include Maya from design — I'll add her.

Requirements doc from James + design input will be our starting agenda items."""


# ─────────────────────────────────────────────
# CORE SUMMARIZATION FUNCTION
# ─────────────────────────────────────────────

def summarize_thread(thread: str, tone: str = "formal") -> str:
    """
    Calls the Gemini API to summarize an email thread.

    Args:
        thread: Raw email thread text.
        tone:   One of 'formal', 'concise', or 'detailed'.

    Returns:
        Structured summary string from the model.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("[ERROR] GEMINI_API_KEY not found. Check your .env file.")
        sys.exit(1)

    client = genai.Client(api_key=api_key)

    system_prompt = SYSTEM_PROMPTS.get(tone, SYSTEM_PROMPTS["formal"])

    user_message = f"Please summarize the following email thread:\n\n{thread}"

    response = client.models.generate_content(
        model="gemini-1.5-flash",
        contents=user_message,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
        )
    )

    return response.text


# ─────────────────────────────────────────────
# OUTPUT FORMATTER
# ─────────────────────────────────────────────

def format_output(summary: str, tone: str, source: str) -> str:
    """Wraps the summary with metadata header and footer."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    divider = "=" * 60
    return (
        f"\n{divider}\n"
        f"  EMAIL THREAD SUMMARIZER  (Powered by Gemini)\n"
        f"  Tone     : {tone}\n"
        f"  Source   : {source}\n"
        f"  Generated: {timestamp}\n"
        f"{divider}\n\n"
        f"{summary}\n\n"
        f"{divider}\n"
    )


# ─────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Summarize an email thread using Google Gemini."
    )
    parser.add_argument(
        "--input", "-i",
        type=str,
        default=None,
        help="Path to a .txt file containing the email thread. Defaults to built-in demo thread."
    )
    parser.add_argument(
        "--output", "-o",
        type=str,
        default=None,
        help="Path to save the summary output. If omitted, prints to stdout."
    )
    parser.add_argument(
        "--tone", "-t",
        type=str,
        choices=["formal", "concise", "detailed"],
        default="formal",
        help="Summary tone/style: formal (default), concise, or detailed."
    )
    args = parser.parse_args()

    # ── Load thread ──────────────────────────
    if args.input:
        if not os.path.exists(args.input):
            print(f"[ERROR] File not found: {args.input}")
            sys.exit(1)
        with open(args.input, "r", encoding="utf-8") as f:
            thread = f.read()
        source = args.input
        print(f"[INFO] Loaded thread from: {args.input}")
    else:
        thread = DEMO_THREAD
        source = "built-in demo thread (Case 1 — Project Kickoff)"
        print("[INFO] No --input provided. Using built-in demo thread.")

    # ── Call API ─────────────────────────────
    print(f"[INFO] Summarizing with tone='{args.tone}' via Gemini ...")
    summary = summarize_thread(thread, tone=args.tone)

    # ── Format output ─────────────────────────
    output = format_output(summary, tone=args.tone, source=source)

    # ── Print or save ─────────────────────────
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"[INFO] Summary saved to: {args.output}")
    else:
        print(output)


if __name__ == "__main__":
    main()
