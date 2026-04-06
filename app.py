"""
app.py — Email Thread Summarization Prototype
HW2 | Generative AI

Uses Google Gemini API (Google AI Studio) + Streamlit UI.
API key is stored in .env and never committed to version control.

Run with:
    streamlit run app.py
"""

import os
from datetime import datetime

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

# ─────────────────────────────────────────────
# LOAD API KEY FROM .env FILE
# ─────────────────────────────────────────────

load_dotenv()

# ─────────────────────────────────────────────
# CONFIGURABLE SYSTEM PROMPTS (tone variants)
# ─────────────────────────────────────────────

SYSTEM_PROMPTS = {
    "Formal": """You are a professional executive assistant specializing in email summarization.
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
[Exactly one of: Resolved | Action Pending | FYI Only]

Rules:
- Do not invent facts not present in the thread.
- Strip out quoted/forwarded repetition.
- If no meaningful content exists, say so explicitly.
- If the thread contains non-English text, incorporate its meaning into the English summary.
 Only include items in "Open Issues / Unresolved Questions" if they are explicitly stated as open questions, pending decisions, or unresolved topics within the thread.
- Do NOT treat missing context, vague references (e.g., "as mentioned earlier"), or unclear information as open issues.
- Do NOT mention limitations such as missing emails, unspecified earlier messages, or lack of context.
- If no explicit open issues are present, output "None".

Definition of Open Issues:
- A question that has not been answered
- A decision that has not been finalized
- A task that is blocked pending clarification
- Resolved: The thread has concluded. All questions are answered, all decisions are made, and no follow-up is required.
- Action Pending: At least one decision has not been finalized, or at least one action item remains open. Someone still needs to do something.
- FYI Only: The thread is purely informational (e.g., an announcement or broadcast). No decision or action is expected from any recipient.""",

    "Concise": """You are a fast, no-fluff email summarizer.
Summarize the email thread in plain bullet points under these headers:
## Summary, ## Decisions, ## Action Items, ## Status
Be brief. One line per bullet. No invented details.""",

    "Detailed": """You are a thorough analyst summarizing email threads for audit and documentation purposes.

Provide a detailed structured summary using these sections:
## Subject
## Participants
## Timeline of Key Events
## Key Discussion Points
## Individual Perspectives
## Decisions Made
## Open Issues / Unresolved Questions
## Next Steps / Action Items
## Status

Instructions:

## Participants
- List all participants mentioned in the thread.

## Timeline of Key Events
- Present events chronologically with timestamps if available.

## Key Discussion Points
- Summarize the main topics discussed.
- Explicitly attribute opinions to individuals when relevant (e.g., "Ben noted...", "Yuna recommended...").
- Do not merge differing viewpoints into a single generalized statement.

## Individual Perspectives
- Provide a bullet list of each participant’s viewpoint.
- Each bullet MUST start with the participant’s name.
- Capture preferences, concerns, evaluations, or recommendations.
- Preserve differences in opinion; do NOT combine multiple people into one bullet.
- If a participant did not express a clear opinion, you may omit them.

## Decisions Made
- List confirmed decisions, or "None".

## Open Issues / Unresolved Questions
- Only include explicitly stated open questions, pending decisions, or blocked items.
- Do NOT infer missing context as an open issue.
- If none, output "None".

## Next Steps / Action Items
- List actions and include owners if mentioned.
- If none, output "None".

## Status
- One of: Resolved | Ongoing | Pending Decision | Informational Only

Rules:
- Do not invent facts not present in the thread.
- Strip out quoted/forwarded repetition.
- Preserve and attribute individual viewpoints; do not collapse multiple participants' opinions into a single generalized statement.
- Ensure all clearly expressed viewpoints are captured in "Individual Perspectives".
- If the thread contains non-English text, incorporate its meaning into the English summary.
"""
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

def summarize_thread(thread: str, tone: str, model: str) -> str:
    """
    Calls the Gemini API to summarize an email thread.

    Args:
        thread: Raw email thread text.
        tone:   One of 'Formal', 'Concise', or 'Detailed'.
        model:  Gemini model ID to use.

    Returns:
        Structured summary string from the model.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        st.error("GEMINI_API_KEY not found. Please check your .env file.")
        st.stop()

    client = genai.Client(api_key=api_key)
    system_prompt = SYSTEM_PROMPTS[tone]
    user_message = f"Please summarize the following email thread:\n\n{thread}"

    response = client.models.generate_content(
        model=model,
        contents=user_message,
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
        )
    )

    return response.text


# ─────────────────────────────────────────────
# STREAMLIT UI
# ─────────────────────────────────────────────

st.set_page_config(
    page_title="Email Thread Summarizer",
    page_icon="✉️",
    layout="wide"
)

st.markdown("""
<style>
    html, body, [class*="css"] {
        font-size: 20px !important;
    }
</style>
""", unsafe_allow_html=True)

st.title("✉️ Email Thread Summarizer")
st.caption("Powered by Google Gemini · HW2 — Generative AI")
st.divider()

# ── Sidebar ──────────────────────────────────
with st.sidebar:
    st.header("⚙️ Settings")

    model = st.selectbox(
        "Gemini Model",
        options=["gemini-2.5-flash", "gemini-3-flash-preview"],
        index=0,
        help=(
            "**gemini-2.5-flash** — Latest stable Flash model\n\n"
            "**gemini-3-flash-preview** — Preview of next-gen Flash model"
        )
    )

    st.divider()

    tone = st.radio(
        "Summary Tone",
        options=["Formal", "Concise", "Detailed"],
        index=0,
        help=(
            "**Formal** — 6 structured sections for professional use\n\n"
            "**Concise** — Short bullet points, fast read\n\n"
            "**Detailed** — Full audit-style with participants & timeline"
        )
    )

    st.divider()
    st.markdown("**Tone descriptions**")
    tone_descriptions = {
        "Formal":   "Executive assistant style — Subject, Key Points, Decisions, Open Issues, Next Steps, Status.",
        "Concise":  "Minimal bullets — Summary, Decisions, Action Items, Status. One line each.",
        "Detailed": "Full audit style — Participants, Timeline, all sections, ambiguity flagged."
    }
    st.info(tone_descriptions[tone])

    st.divider()
    st.markdown("**How to use**")
    st.markdown(
        "1. Paste or load an email thread\n"
        "2. Choose a tone\n"
        "3. Click **Summarize**\n"
        "4. Download the result"
    )

# ── Input area ───────────────────────────────
col1, col2 = st.columns(2, gap="large")

with col1:
    st.subheader("📥 Email Thread Input")

    input_mode = st.radio(
        "Input method",
        ["Paste text", "Upload .txt file", "Load demo thread"],
        horizontal=True
    )

    thread_text = ""

    if input_mode == "Paste text":
        thread_text = st.text_area(
            "Paste your email thread here",
            height=400,
            placeholder="From: ...\nTo: ...\nSubject: ...\n\n[email body]"
        )

    elif input_mode == "Upload .txt file":
        uploaded_file = st.file_uploader("Upload a .txt file", type=["txt"])
        if uploaded_file:
            thread_text = uploaded_file.read().decode("utf-8")
            st.success(f"Loaded: {uploaded_file.name}")
            st.text_area("Preview", thread_text, height=350, disabled=True)

    elif input_mode == "Load demo thread":
        thread_text = DEMO_THREAD
        st.text_area("Demo thread (Case 1 — Project Kickoff)", thread_text, height=350, disabled=True)

# ── Summarize button & output ─────────────────
with col2:
    st.subheader("📤 Summary Output")

    summarize_btn = st.button("▶ Summarize", type="primary", use_container_width=True)

    if summarize_btn:
        if not thread_text.strip():
            st.warning("Please provide an email thread first.")
        else:
            with st.spinner(f"Calling Gemini API ({model}) ..."):
                summary = summarize_thread(thread_text, tone, model)

            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            st.success(f"Done! Generated at {timestamp}")
            st.markdown(summary)

            st.divider()

            # Download button
            download_content = (
                f"EMAIL THREAD SUMMARIZER — Powered by Gemini\n"
                f"Model     : {model}\n"
                f"Tone      : {tone}\n"
                f"Generated : {timestamp}\n"
                f"{'=' * 50}\n\n"
                f"{summary}"
            )
            st.download_button(
                label="⬇️ Download Summary (.txt)",
                data=download_content,
                file_name=f"summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                mime="text/plain",
                use_container_width=True
            )
