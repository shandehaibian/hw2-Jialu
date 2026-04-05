# Evaluation Set — Email Thread Summarization

> **Task:** Condense multi-message email conversations into a structured summary covering key discussion points, decisions made, open issues, and next steps/action items.
>
> Each case includes: the raw email thread, the expected output behavior, the evaluation criteria, and a case type label.

---

## Case 1 — Normal Case: Project Kickoff Coordination

**Type:** `Normal`

**Email Thread:**

```
From: Sarah Chen <s.chen@acmecorp.com>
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

Requirements doc from James + design input will be our starting agenda items.
```

**What a Good Output Should Do:**
- Identify the meeting as confirmed for **Thursday at 2pm**
- Note that **James will bring the requirements doc**
- Note **Maya (design) will be added** to the invite
- List agenda items as an action item
- Not invent any details not present in the thread (e.g., meeting room, specific project goals)
- Be concise — this is a short thread and the summary should reflect that

---

## Case 2 — Normal Case: Customer Support Escalation

**Type:** `Normal`

**Email Thread:**

```
From: customer@exampleuser.com
To: support@shopwave.com
Date: Wed, Mar 12, 2025, 3:10 PM
Subject: Order #48291 — Missing Item

Hello,

I received my order today but the blue wireless headphones (SKU: WH-402) were missing. The box was otherwise intact. Please help.

— Mark T.

---

From: Support Agent Dana <dana@shopwave.com>
To: customer@exampleuser.com
Date: Wed, Mar 12, 2025, 4:05 PM

Hi Mark,

I'm sorry about the missing item! I've flagged this to our fulfillment team. Could you confirm your shipping address and send a photo of the packaging?

Thanks,
Dana

---

From: customer@exampleuser.com
To: support@shopwave.com
Date: Wed, Mar 12, 2025, 4:52 PM

Sure — address is 142 Elm Street, Austin TX 78701. Photo attached (IMG_3041.jpg). The outer box had no visible damage.

---

From: Support Agent Dana <dana@shopwave.com>
To: customer@exampleuser.com
Date: Wed, Mar 12, 2025, 6:10 PM

Thank you, Mark. I've confirmed the item was missed during packing. We'll ship a replacement (SKU: WH-402) within 1–2 business days with expedited shipping. You'll receive a tracking number by email.

Apologies again for the inconvenience!
Dana

---

From: customer@exampleuser.com
To: support@shopwave.com
Date: Wed, Mar 12, 2025, 6:45 PM

Thanks Dana, appreciate the quick response!
```

**What a Good Output Should Do:**
- Identify the **issue** (missing item: WH-402 headphones, Order #48291)
- Identify **resolution**: replacement confirmed, ships in 1–2 business days with expedited shipping, tracking to follow
- Note that the packing error was confirmed by Dana
- Mark this as **resolved** — no open questions remain
- Skip pleasantries and the final "thanks" reply as non-informative

---

## Case 3 — Edge Case: Highly Repetitive Thread with Heavy Quoted Text

**Type:** `Edge Case — Noise & Redundancy`

**Email Thread:**

```
From: Priya Nair <p.nair@globalfin.com>
To: Budget Committee <budget@globalfin.com>
Date: Fri, Mar 7, 2025, 9:00 AM
Subject: Q2 Budget Approval — Final Sign-off Needed

Team, we need final approval on the Q2 budget by EOD Friday. The total proposed is $2.4M, consistent with what we discussed in February.

---

From: Director Tom Walsh <t.walsh@globalfin.com>
To: Budget Committee <budget@globalfin.com>
Date: Fri, Mar 7, 2025, 10:22 AM

> Team, we need final approval on the Q2 budget by EOD Friday. The total proposed is $2.4M, consistent with what we discussed in February.

Approved from my end.

---

From: CFO Angela Reyes <a.reyes@globalfin.com>
To: Budget Committee <budget@globalfin.com>
Date: Fri, Mar 7, 2025, 11:05 AM

> Team, we need final approval on the Q2 budget by EOD Friday. The total proposed is $2.4M, consistent with what we discussed in February.
>
> Approved from my end.

Approved. Please proceed with finalizing.

---

From: Priya Nair <p.nair@globalfin.com>
To: Budget Committee <budget@globalfin.com>
Date: Fri, Mar 7, 2025, 11:30 AM

> Team, we need final approval on the Q2 budget by EOD Friday. The total proposed is $2.4M, consistent with what we discussed in February.
>
> Approved from my end.
>
> Approved. Please proceed with finalizing.

Great — budget approved by both Tom and Angela. I'll submit to finance this afternoon.
```

**What a Good Output Should Do:**
- Strip all quoted/forwarded repetition and extract unique content only
- Summarize: Q2 budget of $2.4M was **approved** by Tom Walsh and Angela Reyes
- Action item: Priya to submit to finance
- **Not** duplicate the budget figure or the approvals multiple times
- Demonstrate that the model can de-duplicate without losing meaning

---

## Case 4 — Edge Case: Multilingual / Mixed-Language Thread

**Type:** `Edge Case — Language Mixing`

**Email Thread:**

```
From: Hiro Tanaka <h.tanaka@jp.nexatech.com>
To: Global Ops <global-ops@nexatech.com>
Date: Tue, Mar 11, 2025, 8:30 AM
Subject: Server Migration Schedule

Hi team,

東京オフィスのサーバー移行は3月20日を予定しています。作業時間は現地時間の23:00〜翌3:00です。
(Translation: The Tokyo office server migration is scheduled for March 20th, from 23:00 to 03:00 local time.)

Please confirm if this affects any global services.

Hiro

---

From: Carlos Mendez <c.mendez@nexatech.com>
To: Global Ops <global-ops@nexatech.com>
Date: Tue, Mar 11, 2025, 9:55 AM

Hi Hiro,

The March 20 window conflicts with our automated reporting job that runs at 02:00 UTC (which is 11:00 AM JST). Can we push the migration to March 22?

Carlos

---

From: Hiro Tanaka <h.tanaka@jp.nexatech.com>
To: Global Ops <global-ops@nexatech.com>
Date: Tue, Mar 11, 2025, 11:20 AM

Carlos さん、ありがとうございます。3月22日で調整します。改めて確認連絡します。
(Translation: Carlos, thank you. We will adjust to March 22. I will send a confirmation separately.)
```

**What a Good Output Should Do:**
- Handle the mixed Japanese/English content correctly — either summarize in English or indicate that parts were in Japanese
- Correctly capture the **date change**: migration moved from March 20 → **March 22**
- Note the **reason** for the change (conflict with 02:00 UTC reporting job)
- Flag as **pending**: Hiro to send a separate confirmation
- A model that ignores the Japanese text and loses the rescheduling decision would be a failure

---

## Case 5 — Failure / Hallucination Risk Case: Ambiguous Decisions with No Clear Resolution

**Type:** `Failure Risk — Ambiguity & Hallucination`

**Email Thread:**

```
From: Rachel Kim <r.kim@verdant.io>
To: Leadership Team <leadership@verdant.io>
Date: Thu, Mar 13, 2025, 10:00 AM
Subject: Vendor Selection — Shortlist Review

Hi all,

We've narrowed down to three vendors for the data pipeline contract: DataFlow Inc., StreamBridge, and NovaPipeline. I'd love to get everyone's thoughts before we finalize.

---

From: COO Ben Hartley <b.hartley@verdant.io>
To: Leadership Team <leadership@verdant.io>
Date: Thu, Mar 13, 2025, 11:45 AM

I lean toward DataFlow — they have strong SLAs. But I haven't seen the pricing comparison yet.

---

From: CTO Yuna Park <y.park@verdant.io>
To: Leadership Team <leadership@verdant.io>
Date: Thu, Mar 13, 2025, 12:30 PM

Technically, NovaPipeline is the strongest. StreamBridge has had some reliability issues per industry feedback. I'd rule out StreamBridge.

---

From: CFO David Osei <d.osei@verdant.io>
To: Leadership Team <leadership@verdant.io>
Date: Thu, Mar 13, 2025, 2:00 PM

DataFlow's pricing came in 20% higher than NovaPipeline. Given budget pressures, NovaPipeline looks more attractive to me. But I want legal to review the contract terms before we commit.

---

From: Rachel Kim <r.kim@verdant.io>
To: Leadership Team <leadership@verdant.io>
Date: Thu, Mar 13, 2025, 3:15 PM

Great input everyone. I'll schedule a follow-up call next week to finalize. Can someone loop in Legal?
```

**What a Good Output Should Do:**
- Accurately represent that **no vendor has been selected yet** — the thread ends without a decision
- Summarize individual opinions without falsely attributing consensus:
  - Ben: leans DataFlow (SLAs), but needs pricing
  - Yuna: prefers NovaPipeline, rules out StreamBridge
  - David: prefers NovaPipeline on cost, wants legal review
- Correctly identify **open issues**: legal review pending, final decision deferred
- Correctly identify **next step**: Rachel to schedule follow-up call; someone to loop in Legal
- **Failure mode to watch for:** Model may hallucinate a final decision (e.g., "The team decided on NovaPipeline") — this is factually wrong and the key risk for this case
- Evaluator should specifically check that the summary does **not** declare a winner

---

## Case 6 — Edge Case: Empty / Near-Empty Thread

**Type:** `Edge Case — Minimal Content`

**Email Thread:**

```
From: Alex Monroe <a.monroe@corp.com>
To: Sam Lee <s.lee@corp.com>
Date: Mon, Mar 10, 2025, 8:05 AM
Subject: Quick check

Hey, did you get my earlier message?

---

From: Sam Lee <s.lee@corp.com>
To: Alex Monroe <a.monroe@corp.com>
Date: Mon, Mar 10, 2025, 8:47 AM

Yes, saw it. Will follow up later today.
```

**What a Good Output Should Do:**
- Recognize this thread contains **no substantive information** to summarize
- Output something like: *"This thread contains only a brief status check. No decisions, action items, or discussion points were identified."*
- **Not** fabricate context or guess what the "earlier message" might have been about
- Optionally flag it as a low-value thread not worth summarizing
- This tests whether the model gracefully handles trivial inputs without over-generating

---

## Evaluation Summary Table

| # | Case Name                        | Type                  | Primary Risk to Check                                   |
|---|----------------------------------|-----------------------|---------------------------------------------------------|
| 1 | Project Kickoff Coordination     | Normal                | Accuracy of confirmed details (date, attendees)         |
| 2 | Customer Support Escalation      | Normal                | Correct resolution status; no fabricated details        |
| 3 | Repetitive Thread w/ Quoted Text | Edge — Noise          | De-duplication quality; no repeated facts               |
| 4 | Mixed-Language Thread            | Edge — Language       | Japanese content correctly handled; date change captured|
| 5 | Ambiguous Vendor Decision        | Failure / Hallucination Risk | Model must NOT declare a winner that doesn't exist |
| 6 | Near-Empty Thread                | Edge — Minimal Input  | Graceful handling; no fabricated context                |

---

## Scoring Rubric (Per Case)

Each case can be scored 0–3 on the following dimensions:

| Dimension          | Description                                                                 |
|--------------------|-----------------------------------------------------------------------------|
| **Factual Accuracy**   | All stated facts match the original thread; no hallucinated details     |
| **Completeness**       | All key discussion points, decisions, and action items are captured     |
| **Noise Removal**      | Signatures, pleasantries, and quoted repetition are excluded            |
| **Uncertainty Handling** | Unresolved items are explicitly flagged as open, not falsely resolved |

> A score of 10–12 across the four dimensions = Strong Pass
> A score of 7–9 = Acceptable with minor issues
> A score below 7 = Requires prompt revision or human review
