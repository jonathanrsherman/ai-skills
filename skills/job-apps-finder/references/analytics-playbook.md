# Analytics Playbook — Job Applications Dashboard Skill

Extended patterns, recipes, and edge-case handling.

---

## Status Taxonomy

The `Status` field is freeform. Values observed in the live tracker (verified):

| Status | Pipeline Bucket | Notes |
|---|---|---|
| Saved | Pre-application | Tracked but not submitted |
| Applied | Active – pending | Submission complete, awaiting response |
| Referred | Active – warm | Inside referral in motion |
| Interviewed | Active – advanced | At least one interview stage |
| Offer | Closed – won | (Not yet observed but reserve for future) |
| Rejected | Closed – lost | Closed by employer |
| Withdrawn | Closed – withdrawn | Jonathan withdrew |
| Closed - Filled | Closed – lost | Filled by another candidate |
| Closed - Removed | Closed – pulled | Posting taken down |

For response-rate math, use the actual observed values:

```python
responses = df['Status'].isin(['Interviewed', 'Referred', 'Offer', 'Rejected']).sum()
base      = df['Status'].isin(['Applied', 'Interviewed', 'Referred', 'Offer', 'Rejected']).sum()
advanced  = df['Status'].isin(['Interviewed', 'Referred', 'Offer']).sum()

response_rate     = responses / base if base else 0
interview_rate    = advanced  / base if base else 0
```

Exclude `Saved` from conversion math — those weren't submitted.

---

## Pandas Recipes

### Load + clean (always run this first)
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

### Status counts + pipeline buckets
```python
status_counts = df['Status'].value_counts()
active_mask = df['Status'].isin(['Applied', 'Referred', 'Interviewed'])
won_mask    = df['Status'].eq('Offer')
lost_mask   = df['Status'].isin(['Rejected', 'Closed - Filled', 'Closed - Removed', 'Withdrawn'])
```

### Skill aggregation (top-N)
```python
from collections import Counter
all_skills = (
    df['ATS Skills'].dropna()
    .str.lower()
    .str.split(',')
    .explode()
    .str.strip()
)
top_skills = Counter(all_skills).most_common(25)
```

### Trend by month
```python
trend = (
    df.dropna(subset=['Posted Date'])
    .set_index('Posted Date')
    .resample('ME')['Company']
    .count()
)
# For chart_display_v0:
labels = [d.strftime('%b %Y') for d in trend.index]
values = trend.values.tolist()
```

### Ideal profile (top decile)
```python
threshold = df['ATS Score'].quantile(0.9)
ideal = df[
    (df['ATS Score'] >= threshold) &
    (df['Status'].isin(['Applied', 'Referred', 'Interviewed', 'Offer']))
]
title_words = (
    ideal['Title'].str.lower()
    .str.replace(r'[^a-z ]', '', regex=True)
    .str.split().explode().value_counts().head(15)
)
```

### Network cross-reference
```python
contacts = pd.read_csv(
    'inputs/Jonathan_Sherman_Contact_Book_Cleaned_20260517.csv',
    low_memory=False,
)
applied = set(df['Company'].dropna().str.strip().str.lower())
contacts['_co'] = contacts['Job Company'].astype(str).str.strip().str.lower()
overlap = contacts[contacts['_co'].isin(applied)]
priority = (
    overlap.groupby('Job Company')['Full Name']
    .count()
    .sort_values(ascending=False)
)
```

---

## JD Matching — Two Approaches

### Approach A: JobScan vocabulary (preferred)
The `JobScan Skills` sheet in the tracker is the controlled vocabulary used
across applications. Use it for consistent matching.

```python
vocab = (
    pd.read_excel(
        'inputs/Jonathan_Shermans_Job_Search_Tracker.xlsx',
        sheet_name='JobScan Skills',
    )['JobScan Skills']
    .dropna().astype(str).str.lower().str.strip().unique()
)

def extract_skills(text: str):
    t = text.lower()
    # Word-boundary match to avoid substring noise
    import re
    hits = set()
    for s in vocab:
        if re.search(rf'\b{re.escape(s)}\b', t):
            hits.add(s)
    return sorted(hits)
```

### Approach B: Naive phrase extraction (fallback)
When the JD has terminology outside the JobScan vocab, fall back to
capitalized-phrase extraction. Flag any out-of-vocab hits as "novel skills"
in the output — Jonathan may want to add them to the master list.

### Predicted ATS Score
```python
jd_skills = extract_skills(jd_text)
# Comparable apps: share ≥ 3 skills with the JD
def overlap_count(row_skills_str):
    if not isinstance(row_skills_str, str): return 0
    row = {s.strip().lower() for s in row_skills_str.split(',')}
    return len(row & set(jd_skills))
df['_overlap'] = df['ATS Skills'].apply(overlap_count)
comparable = df[df['_overlap'] >= 3].sort_values('ATS Score', ascending=False).head(5)
predicted = comparable['ATS Score'].mean()
```

---

## Resume Matching

```python
from docx import Document
doc = Document('inputs/Jonathan_Sherman_s_Resume__2-Pages_.docx')
resume_text = '\n'.join(p.text for p in doc.paragraphs)
resume_skills = set(extract_skills(resume_text))

freq = dict(Counter(all_skills))
top_app_skills = {s for s, c in Counter(all_skills).most_common(40)}

high_leverage = sorted(resume_skills & top_app_skills, key=lambda s: -freq.get(s, 0))
gaps          = sorted(top_app_skills - resume_skills, key=lambda s: -freq.get(s, 0))
low_leverage  = sorted([s for s in resume_skills if freq.get(s, 0) <= 2])
```

---

## Charting via `chart_display_v0`

Recommended chart configurations:

| Use Case | Style | xAxis | Series |
|---|---|---|---|
| Applications/month | line | month labels | application counts |
| Status breakdown | bar | status labels | application counts |
| ATS Score distribution | bar | score bins (0-10, 10-20, …) | counts |
| Top skills | bar | skill names | frequencies |
| Network priority | bar | company names | contact counts |

Always supply an `xAxis.data` array of labels for non-numeric axes. Cap to
top 15 bars for readability on mobile.

---

## Edge Cases

| Situation | Handling |
|---|---|
| Tracker file unreadable | Tell Jonathan, suggest re-uploading; do not proceed. |
| All Status blank | Treat as Saved pipeline; flag data quality. |
| Date filter but Posted Date is NaT | Skip the temporal filter; note it in output. |
| Skill cell null | Skip in aggregation; do not count as zero. |
| 43k contact CSV slow | Filter to applied-companies set before any groupby. |
| Company name mismatch (Google vs Google LLC) | Normalize: lowercase, strip, drop "LLC"/"Inc."/"Ltd."/"Corp" suffixes. |
| JD pasted inline | Skip file load; extract skills directly. |
| Resume attached by user | Read from `inputs/`; otherwise default project resume. |
| Large output table (>15 rows) | Save to `outputs/` and give the finished files to Jonathan. |
| Mobile UI | Lead with headline metric; cap bullets at 5; one chart max. |

---

## Output Style Reminders

- One headline metric or finding leads the response
- Bullets over prose, executive register
- One chart only when it earns its place
- One CTA at the end — never more
- No generic job-search advice; every line is data-grounded
