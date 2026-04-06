# Report — Email Thread Summarization Prototype

**HW2 | Generative AI · Jialu Li · April 2025**

---

## 1. Business Use Case

Knowledge workers — project managers, customer support agents, executives, and team leads — routinely spend significant time reading long email threads to extract a handful of actionable facts. This prototype automates that process by condensing multi-message email conversations into a structured summary covering key discussion points, decisions made, open issues, and next steps.

The workflow targets high-volume professional environments where email is the primary communication channel and where missing a decision or action item carries real operational risk. Automating summarization reduces cognitive load, accelerates response times, and creates a consistent, auditable record of each conversation's outcome — particularly valuable in customer support escalation pipelines and cross-functional project coordination.

---

## 2. Model Choice

**Primary model used: `gemini-2.5-flash`**

This model was selected as the default for its balance of speed, cost-efficiency, and strong instruction-following on structured output tasks. For a summarization workflow requiring consistent formatting across multiple sections, adherence to explicit rules (e.g., "do not invent facts", "strip quoted repetition") was prioritized over raw reasoning depth.

**Also tested: `gemini-3-flash-preview`**

The preview model was made available as a selectable option in the app sidebar. On most test cases it produced comparable results, but showed slightly more verbose output and occasional deviation from the strict formatting rules in the Formal prompt. For a production deployment, `gemini-2.5-flash` offered more predictable adherence to the structured output format.

**Not tested:** Larger models (e.g., Gemini 1.5 Pro) were considered but not evaluated, as the summarization task does not require deep multi-step reasoning — the marginal quality gain would not justify the higher latency and cost for a high-volume workflow.

---

## 3. Baseline vs. Final Design: Prompt Iteration

### Baseline Prompt (v1)

The baseline already used three configurable tone variants with structured section templates and a role-framed persona. The **Formal** prompt defined six output sections and included basic rules (no invented facts, strip repetition, handle non-English text). The **Concise** prompt targeted one-line bullet points under four headers. The **Detailed** prompt listed seven sections and asked the model to include participant names, dates, and flag ambiguity.

While the baseline was a reasonable starting point, running it against the six evaluation cases revealed consistent failure patterns:

| Issue | Observed in |
|---|---|
| Hallucinated open issues | Model invented ambiguities from vague references (e.g., "as mentioned earlier") and treated missing context as open questions | Cases 1, 2, 6 |
| Ambiguous Status values | The four-option Status label (`Resolved \| Ongoing \| Pending Decision \| Informational Only`) produced inconsistent choices — threads with pending actions were labeled "Ongoing" or "Resolved" interchangeably | All cases |
| No definition of Open Issues | Without a precise definition, the model over-flagged: near-resolved threads received spurious open issue bullets | Cases 1, 6 |
| Hallucination guard missing | The model added disclaimers like "note: earlier emails in this thread were not provided" even when the thread was complete | Cases 3, 6 |
| Individual views collapsed (Detailed) | The Detailed prompt asked to "include participant names" but did not enforce per-participant attribution — multi-stakeholder opinions were merged into generalized statements ("the team leaned toward...") | Case 5 |
| Detailed prompt lacked structure | Section headers were listed in a single comma-separated line without per-section instructions, leading to inconsistent depth across sections | Case 5 |

### Final Prompt Design (v3 — current)

The final design preserves the three-tone structure but adds precise definitions, tighter rules, a formal Open Issues taxonomy, and stronger structural scaffolding to each variant.

**Key improvements in the Formal prompt:**

- **Explicit Open Issues definition block:** Rather than relying on the model's judgment, v3 appends a formal definition section that specifies exactly three qualifying conditions: *"A question that has not been answered"*, *"A decision that has not been finalized"*, and *"A task that is blocked pending clarification."* This directly eliminated the spurious open issue bullets seen in Cases 1, 2, and 6.
- **Prohibition on context complaints:** Added the rule *"Do NOT mention limitations such as missing emails, unspecified earlier messages, or lack of context"* after the baseline repeatedly inserted unsolicited disclaimers like "note: earlier emails were not provided."
- **Controlled Status vocabulary with inline definitions:** Replaced the four-option label with exactly three options — `Resolved`, `Action Pending`, `FYI Only` — each with a precise one-sentence definition embedded directly in the prompt. For example: *"Action Pending: At least one decision has not been finalized, or at least one action item remains open."* This eliminated the ambiguous overlap between "Ongoing" and "Pending Decision" observed in the baseline.

**Key improvements in the Detailed prompt:**

- **Individual Perspectives section (new):** Added a dedicated section absent from v1, with mandatory per-participant attribution: *"Each bullet MUST start with the participant's name"* and *"do NOT combine multiple people into one bullet."* This directly solved the opinion-collapsing failure in Case 5, where the baseline merged Ben, Yuna, and David's distinct vendor positions into a single generalized statement.
- **Per-section instruction blocks:** Each of the nine sections now has its own instruction block rather than a single comma-separated header list. For example, the Timeline section specifies *"Present events chronologically with timestamps if available"*, and the Key Discussion Points section adds *"Explicitly attribute opinions to individuals when relevant."*
- **Top-level attribution rule:** Added *"Preserve and attribute individual viewpoints; do not collapse multiple participants' opinions into a single generalized statement"* as a global rule to reinforce the Individual Perspectives requirement across all sections.

**Net result:** On the six eval set cases, the v3 prompt eliminated hallucinated open issues (Cases 1, 2, 6), produced consistent and well-defined status labels, correctly preserved individual stakeholder positions without false consensus (Case 5), and handled multilingual content (Case 4) and quoted repetition (Case 3) within acceptable quality thresholds.

---

## 4. Known Failures and Human Review Requirements

The prototype still has meaningful failure modes that require human oversight. The most significant is **implicit context dependency**: when an email thread references prior conversations, attached documents, or verbal agreements not captured in the thread itself, the model has no access to that context and will either silently omit it or, in edge cases, still infer it incorrectly despite the guardrails. A second persistent failure is **very long threads with interleaved topic shifts** — the model tends to lose earlier sub-threads or flatten them into the dominant topic. Case 6 (near-empty thread) is handled gracefully, but threads that are substantive but deliberately ambiguous (e.g., a thread where everyone is speaking obliquely about a sensitive personnel issue) remain a hallucination risk. Any summary used for compliance, legal documentation, or formal record-keeping should be reviewed by a human before it is stored or acted upon.

---

## 5. Deployment Recommendation

**Recommendation: Conditionally deploy, with guardrails.**

This workflow is ready for deployment in low-stakes summarization contexts — internal project coordination, customer support triage, and meeting follow-up digests — where a slightly imperfect summary still saves significant time and a human would naturally review the original thread before taking action. The structured output format and the configurable tone variants make it practical to integrate into existing tools (email clients, CRMs, project management platforms) via API.

**Deployment is not recommended without human review for:**
- Legal or compliance correspondence
- HR or sensitive personnel communications
- External client-facing summaries used as official records
- Threads that are known to reference external documents or prior conversations

**Recommended conditions for production deployment:**
1. Add a confidence disclaimer to all outputs ("This summary is AI-generated. Verify before acting.")
2. Log all inputs and outputs for audit purposes
3. Implement a human-in-the-loop review step for any summary flagged as `Pending Decision` or containing more than two action item owners
4. Re-evaluate output quality quarterly as the underlying model is updated

---

*Prototype built with Google Gemini API (Google AI Studio) · Streamlit · Python*
