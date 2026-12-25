---
name: resume-customizer
description: >
  Customize Jonathan Sherman's resume to match any job description, producing both DOCX and PDF
  versions with exact formatting. ALWAYS use this skill when Jonathan wants to tailor his resume to
  a job posting, apply for a role, or update his resume based on a job description. Trigger phrases:
  "customize my resume for", "tailor my resume to", "update my resume for this job", "apply for this
  role", "paste a job description", "ATS score", "match my resume to", "optimize for this JD",
  "job description" + "resume", or any request to adapt/edit/customize the resume for a specific
  opening. This skill handles keyword extraction, ATS optimization, bullet point rewriting, summary
  tailoring, and outputs both 1-page and 2-page versions in correct Garamond formatting.
---

> **Works in every tool.** Paths are relative to this skill folder or to the current workspace.
> `inputs/` holds files Jonathan supplies, `work/` holds scratch files and `outputs/` holds finished files.
> Create them if they are missing. If an input file is not there, ask Jonathan for it rather than inventing its contents.

# Resume Customizer — Jonathan Sherman

Produces ATS-optimized, job-tailored DOCX + PDF versions of Jonathan's resume with exact formatting.

## Source Files
- 2-page resume: `inputs/Jonathan_Sherman_s_Resume.docx` (or check uploads for latest)
- 1-page: same file but condensed version
- **Default: 2-page** unless user specifies 1-page

## Exact Formatting Spec

| Element | Value |
|---------|-------|
| Font | Garamond (cs: Times New Roman) |
| Body text size | 10.5pt → sz val="21" in XML |
| Section headers | Bold + SmallCaps + bottom border, sz="21" (10.5pt) |
| Name/heading | 24pt → sz="48" |
| Sub-headings (company, title) | 10.5pt bold |
| Spacing between lines | `w:line="259" w:lineRule="auto"` (≈5pt) |
| Spacing after paragraphs | `w:after="0"` throughout |
| Margins | Top/Bottom/Left/Right = 720 DXA (0.5 in / ~1.27 cm) |
| Page size | US Letter: 12240 × 15840 DXA |
| Bullet indent | `w:left="216" w:hanging="216"` with numId ref |
| Alignment | Justified (`w:jc w:val="both"`) for summary; left for bullets |
| Company/Title | Left-aligned, tabs separate from Location/Date on right |
| Section label style | `<w:b/><w:bCs/><w:smallCaps/>` + bottom border `w:val="single" w:sz="12"` |
| Skills/Certs/Memberships | Single paragraph, inline separated by semicolons |

## Workflow

### Step 1 — Parse Job Description
When user pastes a JD, extract:
- **Hard keywords**: tools, platforms, technologies, certifications named explicitly
- **Soft keywords**: leadership competencies, domain expertise, methodologies (Agile, etc.)
- **Role level signals**: IC vs. manager, strategic vs. tactical
- **Industry/domain**: e.g., AI/ML, data analytics, consulting, music/entertainment
- **Top 10–15 keywords most likely in ATS filter** — flag these as PRIORITY

### Step 2 — Gap Analysis
Compare extracted keywords against current resume. Identify:
- ✅ Already present (strong match)
- ⚠️ Partially present (needs emphasis)
- ❌ Missing but Jonathan has relevant experience for (add to bullets)
- 🚫 Genuinely absent (do not fabricate — skip or note)

Present a brief table to the user: keyword | status | recommended action

### Step 3 — Tailoring Plan
Ask user to confirm or adjust before rewriting, unless user says "just do it" / "go ahead":
- Which summary angle to lead with
- Which 2–3 bullet points per role to swap/rewrite
- Any keywords to add to skills section

### Step 4 — Rewrite Content
Rewrite only what's needed:
1. **Summary**: Reframe opening 1–2 sentences to mirror JD language/priorities; keep factual anchors
2. **Bullet points**: Swap or rephrase 2–4 bullets per relevant role to surface JD keywords; preserve metrics
3. **Skills section**: Add or reorder skill categories to front-load JD-relevant tools
4. Do NOT change: dates, companies, titles, education, certifications, contact info

### Step 5 — Build DOCX

Use the edit-existing-document approach (unpack → edit XML → repack).

**Source**: Copy the resume from project files or uploads:
```bash
cp inputs/Jonathan_Sherman_s_Resume.docx work/resume_base.docx
# Or from uploads if a newer version exists:
# cp inputs/Jonathan_Sherman_s_Resume__2_pages_.docx work/resume_base.docx
```

**Unpack:**
```bash
python3 scripts/office.py unpack work/resume_base.docx work/resume_edit/
```

**Edit** `work/resume_edit/word/document.xml`:
- Locate and replace summary text in the `<w:t>` tag within the justified paragraph after "Professional Summary:" header
- Locate bullet `<w:t>` elements under each company section and replace text
- Locate Skills paragraph `<w:t>` and update inline text
- Preserve ALL `<w:pPr>`, `<w:rPr>`, spacing, numbering, and font attributes exactly
- Never change paragraph structure — only swap `<w:t>` content within existing runs

**Repack:**
```bash
python3 scripts/office.py pack work/resume_edit/ outputs/Jonathan_Sherman_Resume_[CompanyName].docx
```

### Step 6 — Generate PDF
```bash
python3 scripts/office.py pdf outputs/Jonathan_Sherman_Resume_[CompanyName].docx outputs/
```

### Step 7 — ATS Score Report
Calculate and report:

```
ATS Match Score: XX/100

Breakdown:
- Keyword match:     XX/40  (# of priority keywords present / total)
- Skills alignment:  XX/25  (tools/platforms matched)
- Role level fit:    XX/20  (strategic/IC/manager signals)
- Format/structure:  XX/15  (clean parse, no tables, standard sections)

Top matched keywords: [list 5–8]
Missing from JD: [list any gaps]
Recommendation: [1 sentence]
```

### Step 8 — Deliver Files
Present both files as downloads or links. Name convention:
- `Jonathan_Sherman_Resume_[CompanyOrRole].docx`
- `Jonathan_Sherman_Resume_[CompanyOrRole].pdf`

---

## 1-Page Version
If user requests 1-page:
- Trim to top 3 roles only (WEF, Return Records, Deloitte or most relevant 3 to JD)
- Reduce to 3 bullets per role
- Condense summary to 3–4 sentences
- Keep Education (most recent 2 degrees only)
- Keep Skills + Certifications as single paragraph
- Remove Contract Assignments section
- Remove SOAS education entry if space is needed

## Key Rules
- Never fabricate experience, metrics, or credentials
- Preserve all `<w:rPr>` formatting inside `<w:t>` swaps
- Use `xml:space="preserve"` on any `<w:t>` with leading/trailing spaces
- Bullets use existing `numId` references — do NOT add new numbering configs
- Smart quotes via XML entities: `&#x2019;` for apostrophe, `&#x2014;` for em dash
- Test with `python3 scripts/office.py validate` before PDF conversion
