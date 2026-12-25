---
name: career-networking-skill
description: >
  Search and activate Jonathan Sherman's Career Networking Dashboard to surface
  relevant contacts, generate ranked shortlists, and draft personalized outreach.
  ALWAYS use this skill when Jonathan asks to find contacts, search his network,
  identify outreach targets, prep for a job application, find sponsorship leads,
  identify networking opportunities, or draft any message to a specific contact
  or contact segment. Trigger on phrases like "who should I reach out to",
  "find contacts for", "pull from my network", "who do I know at", "sponsorship
  contacts", "networking targets", "outreach list", "who can help me with",
  "search my dashboard", or any request to activate, query, or use the Career
  Networking Dashboard.
---

> **Works in every tool.** Paths are relative to this skill folder or to the current workspace.
> `inputs/` holds files Jonathan supplies, `work/` holds scratch files and `outputs/` holds finished files.
> Create them if they are missing. If an input file is not there, ask Jonathan for it rather than inventing its contents.

# Career Networking Skill

A skill for querying Jonathan Sherman's Career Networking Dashboard and
transforming results into actionable contact lists, ranked shortlists, and
ready-to-send outreach drafts.

---

## Step 0 — Understand the Request

Before searching, classify the request along two axes:

**Use Case** (one or more):
- `job_search` — targeting hiring managers, referrals, or internal champions
- `networking` — relationship-building, coffee chats, introductions
- `sponsorship` — brand/event sponsors for Return Records or The Ethereal
- `artist_outreach` — A&R, collaboration, or booking targets
- `general` — open-ended network query

**Output Needed** (one or more):
- `contact_table` — filtered list with key fields
- `ranked_shortlist` — top 3–5 contacts with rationale
- `outreach_draft` — personalized message ready to send

If the request is ambiguous, make a reasonable inference and proceed — do not
ask clarifying questions unless the use case is completely unclear.

---

## Step 1 — Search the Career Networking Dashboard

Search the project files or the current workspace to locate the dashboard and relevant contact
data. Run targeted queries based on the classified use case:

```
# Example queries per use case
job_search:     "hiring manager contacts [company or role]"
networking:     "network contacts [industry or sector]"
sponsorship:    "sponsor contacts [category or brand tier]"
artist_outreach:"artist contacts [genre or market]"
general:        "[user's keyword(s)]"
```

Run **multiple searches** if the request spans categories or companies.
Pull all relevant rows/entries from the dashboard before proceeding.

---

## Step 2 — Filter and Rank Contacts

Apply filters from the user's input:

| Filter Dimension | Examples |
|---|---|
| Use case | Job search, sponsorship, networking |
| Industry / sector | Tech, music, finance, media |
| Company | Specific firm name |
| Relationship tier | Warm (met/connected), Cold (unmet), Alumni |
| Contact role | Decision-maker, peer, connector, champion |
| Recency | Last contacted date (prefer recent or never-lapsed) |

**Ranking logic (default):**
1. Warm relationship + decision-maker relevance → highest priority
2. Mutual connections or shared context
3. Cold but high-value (title/company fit)

---

## Step 3 — Format the Output

Deliver the output format(s) matching what was requested. Use the templates below.

### Contact Table

| Name | Company | Role | Contact Info | Relationship | Last Contact | Notes |
|---|---|---|---|---|---|---|
| [Name] | [Co] | [Role] | [Email/LinkedIn] | Warm/Cold | [Date] | [Context] |

Keep to the most relevant columns. Trim rows with no actionable path.

---

### Ranked Shortlist

**Top Contacts for [Use Case]:**

1. **[Name]** — [Company], [Role]
   - Why: [1-sentence rationale — relationship strength + relevance]
   - Action: [Specific next step]

2. **[Name]** — [Company], [Role]
   - Why: [rationale]
   - Action: [next step]

*(3–5 contacts maximum unless more are explicitly requested)*

---

### Outreach Draft

Use Jonathan's standard communication style:
- Email: 2 short paragraphs + 3–4 bullets + clear CTA
- LinkedIn/DM: 3–5 sentences, conversational, no fluff
- Text: 2–3 sentences max

Pre-fill with contact-specific details pulled from the dashboard (name,
company, shared context, last interaction if known).

**Template — Networking / Coffee Chat:**
```
Subject: Connecting — [Shared Context or Mutual Topic]

Hi [First Name],

[1 sentence: who Jonathan is + relevant shared context or connection point.]
[1 sentence: why reaching out now — specific, not generic.]

A few things I'd love to get your perspective on:
- [Specific topic 1]
- [Specific topic 2]
- [Specific topic 3]

Would you be open to a 20-minute call in the next few weeks? Happy to work
around your schedule.

Best,
Jonathan Sherman
[Title] | [Relevant org]
```

**Template — Job Search / Referral Ask:**
```
Subject: [Role] at [Company] — Would Love Your Perspective

Hi [First Name],

I came across the [Role] opening at [Company] and immediately thought of
our [connection point]. Your experience in [their domain] makes your
perspective invaluable here.

I'm particularly drawn to this role because:
- [Reason 1 — specific to company/team]
- [Reason 2 — skills alignment]
- [Reason 3 — shared mission or context]

If you'd be willing to share any context on the team or pass along my
profile, I'd be incredibly grateful. I've attached my resume for reference.

Thanks in advance,
Jonathan Sherman
```

**Template — Sponsorship Outreach:**
```
Subject: Partnership Opportunity — [Event/Initiative] x [Their Brand]

Hi [First Name],

[Jonathan's role + Return Records/Ethereal context in 1 sentence.]
[Why their brand is the right fit — specific alignment, not generic.]

Here's what the partnership includes:
- [Deliverable 1]
- [Deliverable 2]
- [Deliverable 3]

I'd love to set up a 20-minute intro call to explore fit. Are you available
[timeframe]?

Jonathan Sherman
CEO, Return Records | Advisor, The Ethereal
```

---

## Step 4 — Confirm and Iterate

After delivering output:
- If a contact table was returned: ask "Want me to draft outreach for any of these?"
- If a ranked shortlist was returned: ask "Ready to draft messages for the top picks?"
- If an outreach draft was returned: ask "Want to adjust tone, length, or add contact-specific detail?"

Keep follow-up to **one question max.**

---

## Reference

See `references/use-case-guide.md` for extended examples and edge case handling
per use case type.
