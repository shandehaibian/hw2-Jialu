# HW2 - Jialu

## Overview

## Demo
[▶ Watch the demo video](https://youtu.be/L6VFOlqGoUI)

## Workflow Chosen
Email Thread Summarization — condensing multi-message email conversations into a clear, structured summary.

## User
The primary users are knowledge workers such as project managers, team leads, customer support agents, or executives who need to quickly understand the status of ongoing discussions without reading entire email threads.

## Input
The system receives a multi-message email thread, which may include replies, forwards, quoted text, and signatures. The content is often unstructured, repetitive, and may contain irrelevant information.

## Output
The system produces a structured summary that typically includes:
- Key discussion points
- Decisions made
- Open issues or unresolved questions
- Next steps or action items

## Value of the Task
This task is valuable to automate because email threads can be long, redundant, and time-consuming to read. Automating summarization:
- Saves time and improves productivity
- Reduces the risk of missing important information
- Helps users quickly align on decisions and next steps
- Standardizes how information is communicated across teams

## Setup

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure your API key
The app uses a `.env` file to store your Google AI Studio API key securely.
Open `.env` and paste your key:
```
GEMINI_API_KEY=your_google_ai_studio_api_key_here
```
> The `.env` file is listed in `.gitignore` and will **never** be committed to version control.

---

## Usage

### Launch the Streamlit app
```bash
streamlit run app.py
```
The app will open automatically in your browser at `http://localhost:8501`.

### App features

| Feature | Description |
|---------|-------------|
| **Paste text** | Type or paste an email thread directly into the text area |
| **Upload file** | Upload a `.txt` file containing the email thread |
| **Demo thread** | Load a built-in example thread (Case 1 — Project Kickoff) |
| **Tone selector** | Choose summary style from the sidebar |
| **Download** | Save the generated summary as a `.txt` file |

### Tone options

| Tone | Description |
|------|-------------|
| `Formal` | Executive assistant style — 6 structured sections (Subject, Key Discussion Points, Decisions, Open Issues, Next Steps, Status) |
| `Concise` | Minimal bullet points — fast one-line-per-item read |
| `Detailed` | Full audit-style — includes participants, timeline, and flags ambiguity |

---

## Files
- `app.py` — main application (Gemini API)
- `requirements.txt` — Python package dependencies
- `.env` — API key storage *(git-ignored, never committed)*
- `.gitignore` — prevents secrets and cache files from being uploaded
- `prompts.md` — prompt designs
- `eval_set.md` — evaluation set (6 test cases + scoring rubric)
- `report.md` — report
