---
name: return-records-letterhead
description: >
  Format any document, letter, or content into official Return Records letterhead — producing both DOCX and PDF output. ALWAYS use this skill when Jonathan asks to put anything on official letterhead, create an official document, write a letter on behalf of Return Records, draft a legal document, NDA, agreement, recommendation letter, or term sheet for the label. Trigger on phrases like "put this on letterhead", "official letter", "on Return Records letterhead", "format as an official document", "draft a legal letter", "write a recommendation letter", "prepare an NDA", "create a term sheet", "make it official", or any request to produce a formatted letter or legal document under the Return Records brand. This skill is the single, mandatory path for all Return Records official document production — never produce raw text or a generic Word doc without using this skill.
---

> **Works in every tool.** Paths are relative to this skill folder or to the current workspace.
> `inputs/` holds files Jonathan supplies, `work/` holds scratch files and `outputs/` holds finished files.
> Create them if they are missing. If an input file is not there, ask Jonathan for it rather than inventing its contents.

# Return Records Letterhead Skill

Converts any content into a properly formatted Return Records official document — DOCX + PDF output.

---

## Brand Specs

| Property | Value |
|---|---|
| Company Name | Return Records Retail & Entertainment LLC |
| Address | 123 Mulberry Street APT 1 • New York, NY 10013 |
| Contact | info@returnrecords.com • (301) 335-2794 |
| Font | Helvetica Neue / HelveticaNeueLT Pro 45 Lt |
| Header font size | 20pt (w:sz val="40") |
| Subheader font size | 10pt (w:sz val="20") |
| Body font size | 12pt (w:sz val="24") |
| Margins | Narrow — 720 DXA (0.5 in) on all sides |
| Page size | US Letter (12240 x 15840 DXA) |
| Logo icon | `assets/logo_icon.png` — 199x199px square (the vinyl/record icon) |
| Logo wordmark | `assets/logo_wordmark.png` — 306x83px wide (the "Return Records" text logo) |

---

## Workflow

### Step 1 — Determine document type and generate content

Before writing any code, determine which document type applies:

| Type | Description | Reference template |
|---|---|---|
| `letter` | Official letter, recommendation, general correspondence | Letterhead template |
| `agreement` | Artist/vendor/partner agreements, contracts | `assets/Return_Records_Agreement_Template.docx` |
| `nda` | Non-disclosure agreements | `assets/Return_Records_Non-Disclosure_Agreement.docx` |
| `term_sheet` | Term sheets, deal memos | Letterhead template |

**For `agreement` and `nda` types**: Read the relevant template with `python3 scripts/office.py text`, then customize the content to the user's request rather than building from scratch.

**For `letter` and `term_sheet` types**: Generate content from scratch following the letter structure below.

---

### Step 2 — Copy the letterhead template as the base

**Always start from the real letterhead template** to preserve logos, font embeddings, header/footer structure, and page settings:

```bash
cp assets/Return_Records_Letterhead.docx work/output_draft.docx
python3 scripts/office.py unpack work/output_draft.docx work/letter_unpacked/
```

---

### Step 3 — Replace body content via XML editing

Edit `letter_unpacked/word/document.xml` directly using the file editing tool. Locate the placeholder content (e.g., `[Company Name]`, `[Attention Details]`, the lorem ipsum body paragraphs) and replace with actual content.

**Standard letter structure** (replace placeholders in document.xml):

```
[Date — auto-generated DATE field already in template, leave as-is]

[Recipient Company / Name]
[Attention / Title]
[Address Line 1]
[Address Line 2]

[Salutation],

[Body paragraphs — 12pt HelveticaNeueLT Pro 45 Lt]

[Closing],

Jonathan Sherman
CEO & Founder, Return Records
```

**XML run format to use for all body text** (copy this pattern — preserves correct font/size):

```xml
<w:r>
  <w:rPr>
    <w:rFonts w:ascii="HelveticaNeueLT Pro 45 Lt" w:eastAsia="Helvetica Neue" w:hAnsi="HelveticaNeueLT Pro 45 Lt" w:cs="Helvetica Neue"/>
    <w:sz w:val="24"/>
    <w:szCs w:val="24"/>
  </w:rPr>
  <w:t>Your text here</w:t>
</w:r>
```

For **bold** text (subheadings, company name in header area):
```xml
<w:rPr>
  ...fonts...
  <w:b/>
  <w:sz w:val="40"/>  <!-- 20pt for headers -->
  <w:szCs w:val="40"/>
</w:rPr>
```

---

### Step 4 — Repack and validate

```bash
python3 scripts/office.py pack work/letter_unpacked/ outputs/Return_Records_[DocumentName].docx
python3 scripts/office.py validate outputs/Return_Records_[DocumentName].docx
```

---

### Step 5 — Convert to PDF

```bash
python3 scripts/office.py pdf outputs/Return_Records_[DocumentName].docx outputs/
```

---

### Step 6 — Present both files

Deliver both the DOCX and PDF to Jonathan. Present DOCX first (primary), then PDF.

---

## Critical Rules

- **Never rebuild the letterhead from scratch** — always copy and edit the template. The logo positioning uses anchored floating images that are extremely difficult to recreate from code.
- **Preserve the DATE field** in the template — it auto-updates to today's date.
- **Font fallback**: If Helvetica Neue is unavailable in the rendering environment, the docx will still display correctly in Word/Google Docs. Do not substitute with Arial in the XML.
- **Margins are 720 DXA (0.5 in / narrow)** on all sides — do not change.
- **Footer has page numbers** centered — the template handles this automatically.
- **For agreements/NDAs**: Edit the existing template content rather than replacing all paragraphs — preserve section headers, numbering, and legal structure.

---

## File Naming Convention

| Type | Filename |
|---|---|
| Letter | `Return_Records_Letter_[RecipientName]_[YYYY-MM-DD].docx` |
| Agreement | `Return_Records_Agreement_[PartyName]_[YYYY-MM-DD].docx` |
| NDA | `Return_Records_NDA_[PartyName]_[YYYY-MM-DD].docx` |
| Term Sheet | `Return_Records_TermSheet_[PartyName]_[YYYY-MM-DD].docx` |

Always produce both `.docx` and `.pdf` versions.
