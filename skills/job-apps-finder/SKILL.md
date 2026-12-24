---
name: job-apps-finder
description: >
  Query and analyze Jonathan Sherman's Job Applications Dashboard (Job Search
  Tracker) to surface analytics, trends, skill aggregations, status reports,
  ideal-position profiles, charts, and cross-references against his network
  and resume. ALWAYS use this skill when Jonathan asks about his applications
  data, pipeline metrics, application history, ATS scores, applied companies,
  application-wide skill patterns, conversion rates, or wants to match a job
  description or resume against his existing applications. Trigger on phrases
  like "applications dashboard", "what companies have I applied to", "summary
  of my job search", "applications status report", "trend analysis on my
  applications", "ideal job profile", "match this JD against my applications",
  "skills from my applications", "ATS score pattern", "pipeline metrics",
  "applications by status", "cross-reference my applications with my network",
  "give me a chart of my applications", or any request to query, analyze, or
  visualize the Job Search Tracker dataset.
---

> **Works in every tool.** Paths are relative to this skill folder or to the current workspace.
> `inputs/` holds files Jonathan supplies, `work/` holds scratch files and `outputs/` holds finished files.
> Create them if they are missing. If an input file is not there, ask Jonathan for it rather than inventing its contents.

# Job Applications Dashboard Skill

A skill for turning the Job Search Tracker (~1,447 historical applications)
into actionable intelligence — pipeline summaries, skill aggregations, trend
analysis, ideal-position profiles, JD/resume matching, and network
cross-references. Pairs with the `career-networking-skill` for outreach
follow-through.

---

## Step 0 — Classify the Request

Categorize the ask into one or more **use cases**:

- `status_report` — pipeline counts, conversion rates, recent activity
- `skill_aggregation` — ranked skill frequency across applications
- `company_analytics` — applied companies, by status / industry / score
- `trend_analysis` — temporal patterns (apps per month, ATS score over time)
- `ideal_profile` — synthesize patterns from top-decile applications
- `network_cross_ref` — applied-company × network-contact overlap
- `jd_match` — score a new JD against historical applications
- `resume_match` — gap analysis between resume and applications dataset
- `freeform_query` — anything else (one-off question about the data)

And the **output type**:
- `summary` — narrative bullets
- `table` — structured rows
- `chart` — visualization via `chart_display_v0`
- `ranked_list` — top N with rationale

If ambiguous, make a reasonable inference and proceed. Do **not** ask
clarifying questions unless the use case is fundamentally unclear.

---

## Step 1 — Load the Data

Primary data lives at `inputs/Jonathan_Shermans_Job_Search_Tracker.xlsx`,
sheet `Applications`. Always load fresh — Jonathan updates this regularly.

```python
import pandas as pd
df = pd.read_excel(
    'inputs/Jonathan_Shermans_Job_Search_Tracker.xlsx',
    sheet_name='Applications', engine='openpyxl',
)
df = df.dropna(subset=['Company'])
df['Status'] = df['Status'].fillna('Saved').astype(str).str.strip()
df['Posted Date'] = pd.to_datetime(df['Posted Date'], errors='coerce')
df['ATS Score'] = pd.to_numeric(df['ATS Score'], errors='coerce')
```

**Schema (Applications sheet):**

| Field | Type | Notes |
|---|---|---|
| Title | str | Role title |
| Company | str | Employer |
| Location | str | City, State |
| Posted Date | datetime | Use for trend analysis |
| ATS Skills | str | Comma-separated skill string from JobScan |
| ATS Score | float | 0.0–1.0 — multiply ×100 for % |
| Link | str | Job posting URL |
| Status | str | Applied, Rejected, Interview, Offer, etc. |
| Resume/Cover Letter | str | Y/N flag |
| Recruiter Contact | str | Y/N flag |
| Added to Teal | str | Y/N flag |

**Secondary data (load only when the use case needs it):**
- `inputs/Jonathan_Shermans_Target_Companies.xlsx` — target list & recruiters
- `inputs/Jonathan_Sherman_Contact_Book_Cleaned_20260517.csv` — 43,471 contacts (network cross-ref)
- `inputs/Jonathan_Shermans_Workday_Skills.xlsx` — curated skill master list
- `JobScan Skills` sheet inside the tracker — controlled vocabulary for JD matching
- `inputs/Jonathan_Sherman_s_Resume__2-Pages_.docx` — default resume for resume_match

---

## Step 2 — Execute Analysis by Use Case

### status_report
Count by Status, compute response rate, surface most recent N apps, flag
interview/offer pipeline. Treat blank Status as "Saved" (pre-application).

### skill_aggregation
Split `ATS Skills` by comma, normalize (lowercase, strip), count frequency.
Default: top 25 with counts. Accepts optional filters: Status, Company,
date range.

### company_analytics
GroupBy Company → count, avg ATS Score, status distribution. Distinct
company list for "where have I applied" queries.

### trend_analysis
Resample `Posted Date` by month (or quarter for multi-year) → application
count. Optionally overlay average ATS Score to show targeting quality.

### ideal_profile
Filter to top-decile ATS Score AND positive Status signals (Applied,
Interview, Offer). Aggregate Title keywords, top skills, locations,
industries. Output: 6–8 line "ideal role profile" summary.

### network_cross_ref
Pull distinct applied companies → match against `Job Company` in the Contact
Book CSV. Surface companies where Jonathan has applied AND has contacts.
Rank by contact count. This is the hand-off point to `career-networking-skill`.

### jd_match
Given a JD (pasted text or attached file), extract candidate skills using
the JobScan vocabulary. Compute:
1. **Skill overlap** with the aggregated application-skills frequency table
2. **Comparable applications** — top 5 historical apps with overlapping
   skills, sorted by ATS Score
3. **Predicted ATS Score** — average across the comparable set
4. **Network coverage** — does Jonathan have contacts at the target company?

### resume_match
Default resume: `inputs/Jonathan_Sherman_s_Resume__2-Pages_.docx`. Read
via `python-docx`, extract text, match against vocabulary. Output three
buckets:
1. **High-leverage matches** — on resume AND high-frequency in apps
2. **Resume gaps** — high-frequency in apps but missing from resume
3. **Low-leverage** — on resume but rare in apps (consider trimming)

### freeform_query
Use pandas + reasoning. Keep output executive-style: bullets, metrics, one
chart if it earns its place, one CTA at the end.

---

## Step 3 — Format the Output

### Summary (default for status_report, ideal_profile)
- Lead with one headline metric or finding
- 3–6 bullets max
- One concrete next action at the end

### Table
Markdown table, ≤ 8 columns, ≤ 15 rows. Sort by relevance (usually
descending count or ATS Score). For larger result sets, save to
`outputs/` and give the finished files to Jonathan.

### Chart
Use `chart_display_v0` for time-series, distributions, comparisons. Defaults:
- Applications per month → line
- Status breakdown → bar
- ATS Score distribution → bar (binned)
- Top-N skills → bar (sorted descending)

### Ranked List
```
1. **[Company / Skill / Role]** — [headline metric]
   - [1-line rationale]
   - [optional next action]
```

Keep to 3–5 unless more is explicitly requested.

---

## Step 4 — Offer One Next Action

Close with a single follow-up CTA aligned with the result:

- status_report → "Want me to draft outreach for the active pipeline?"
- skill_aggregation → "Want me to fold the top gaps into your resume?"
- company_analytics → "Want a list of companies you've never applied to in your top sectors?"
- jd_match → "Ready to tailor your resume for this role?"
- network_cross_ref → "Want me to draft a referral ask to the top contact?"
- resume_match → "Want me to revise the resume to close the gaps?"

**One question max.** No filler.

---

## Reference

See `references/analytics-playbook.md` for pandas recipes, status taxonomy,
JD parsing fallbacks, and edge-case handling.
