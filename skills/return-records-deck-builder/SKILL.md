---
name: return-records-deck-builder
description: >
  Build polished Return Records business case PPTX decks from any business idea, problem, or opportunity.
  Use this skill whenever Jonathan asks to: create a business case deck, build a presentation for a client or vendor,
  pitch a new idea or initiative at Return Records, or format a business proposal into slides. Also trigger for
  phrases like "make me a deck", "create slides for", "build a business case for", "I need a presentation about",
  "put together a deck", "create a pitch for", or any request to package a business idea into a presentation.
  This skill researches the problem, structures the case, selects appropriate slide layouts from the Return Records
  template, and outputs a production-ready .pptx file. ALWAYS use this skill when a business deck or presentation
  is needed — never start from scratch when the Return Records template is available.
---

> **Works in every tool.** Paths are relative to this skill folder or to the current workspace.
> `inputs/` holds files Jonathan supplies, `work/` holds scratch files and `outputs/` holds finished files.
> Create them if they are missing. If an input file is not there, ask Jonathan for it rather than inventing its contents.

# Return Records Deck Builder

Produces business case PPTX decks in Jonathan Sherman's exact Return Records brand format.

---

## Template Reference

The master template lives in `Return_Records_Business_Case_Template.pptx` (same directory as this file).

**Brand palette:**
| Color | Hex |
|-------|-----|
| Red (primary) | `#CC2C1D` |
| Blue (accent) | `#1A428E` |
| Black | `#000000` |
| White | `#FFFFFF` |
| Gray | `#A6A6A6` |

**Fonts:** Headers → Lulo Clean · Body/paragraphs → Helvetica

**Slide inventory (14 slides):**

| Slide | Layout Type | Best For |
|-------|-------------|----------|
| 1 | Title / Cover — dark red concert photo, white wordmark | Opening cover |
| 2 | Text + Full-bleed photo (right) — 5-bullet body | Executive summary, background |
| 3 | Two-column 3-section bullets — photo left panel | Problem statement, market context |
| 4 | Pie chart + bullets + sidebar stat — photo right | Market share, composition data |
| 5 | Bar chart + bullets — photo right | Revenue trends, comparisons |
| 6 | Line chart + bullets — photo right | Growth over time, projections |
| 7 | KPI grid — red/dark bg — 3 rows × ($ + %) | Financial highlights, key metrics |
| 8 | Mixed: bullets left + 3 large % stat cards right | Split analysis, key findings |
| 9 | Full-width text + bullets — photo right | Strategy narrative, recommendations |
| 10 | Metrics dashboard — KPI row + 4-column grid | Business model, pricing tiers |
| 11 | Circular icon hub diagram | Services/offerings overview |
| 12 | Data table — 6 rows × 4 columns | P&L, financial projections, comparison |
| 13 | Arrow process flow (5 steps) + icons | Roadmap, implementation phases |
| 14 | Closing slide — red tinted photo, Return Records logo | Thank you / back cover |

---

## 8-Step Execution Workflow

### Step 1 — Research the Problem
Before structuring anything, web-search for:
- Market size, TAM/SAM/SOM for the relevant industry
- Current trends and recent developments (last 12–18 months)
- Competitor landscape and analogous business models
- Relevant financial benchmarks (margins, multiples, revenue models)

Synthesize into 6–8 bullet-point findings to use throughout the deck.

### Step 2 — Define the Business Case Structure
Map the case to a standard narrative arc:
1. **Cover** — topic + subtitle
2. **Executive Summary** — 1-paragraph hook + 5 key points
3. **Problem / Opportunity** — why this matters now
4. **Market Analysis** — size, growth, competitive landscape
5. **Revenue/Financial Model** — projections, unit economics
6. **KPI Highlights** — top 3–6 metrics with $ and %
7. **Solution / Strategy** — what Return Records will do
8. **Implementation Roadmap** — 3–5 phases with timeline
9. **Financial Table** — 4-column P&L or scenario model
10. **Closing** — CTA or summary statement

Adjust sections up/down based on deck length requested (default: 10–12 slides).

### Step 3 — Map Content to Slide Layouts

Select slides from the inventory above. Standard mapping:

| Section | Recommended Slide(s) |
|---------|----------------------|
| Cover | Slide 1 |
| Executive Summary | Slide 2 |
| Problem / Context | Slide 3 |
| Market Share / Composition | Slide 4 |
| Revenue Trends | Slide 5 or 6 |
| KPI Grid | Slide 7 |
| Key Stats + Analysis | Slide 8 |
| Strategy Narrative | Slide 9 |
| Business Model / Metrics | Slide 10 |
| Services / Offerings | Slide 11 |
| Financial Table | Slide 12 |
| Roadmap | Slide 13 |
| Closing | Slide 14 |

Only include sections relevant to the specific case. Remove slides that don't add value.

### Step 4 — Analyze Financials
For every deck, calculate or estimate:
- Revenue potential (Y1, Y2, Y3)
- Cost structure (COGS, OpEx, gross margin %)
- Break-even analysis
- Key unit economics (CAC, LTV, ARPU, ticket yield — whichever apply)
- ROI or IRR if investment is involved

Use real numbers from research where available; model estimates otherwise.

### Step 5 — Write All Slide Content
Write content for each selected slide following these rules:
- **Titles:** 4–6 words, ALL CAPS or Title Case (match template style)
- **Subheads:** 1 declarative sentence (10–15 words max)
- **Bullets:** Start with bold label + colon (e.g., `**Revenue Model:**`), then 1–2 sentences
- **Stats:** Specific numbers — always include $ sign, %, or unit
- **KPI blocks:** Format as `$X.XM` / `XX%` / `$XXK` with 1-line description
- **Table rows:** Keep row labels short; 4 columns max (Item, Y1, Y2, Y3)
- Keep every slide tight — no filler or padding sentences

### Step 6 — Build the PPTX

If this tool has its own pptx skill, read it and its editing guide first.

**Workflow:**
1. Unpack the template: `python3 scripts/office.py unpack Return_Records_Business_Case_Template.pptx unpacked/`
2. Identify which slide XML files map to the selected layouts (slide1.xml through slide14.xml)
3. Duplicate needed slide XMLs and rename in sequence for the output deck
4. Edit content in each XML — replace all lorem ipsum placeholders with real content
5. Preserve all formatting, shapes, colors, and fonts from the original template
6. Do NOT change font colors, background colors, or layout geometry
7. Pack to output: `python3 scripts/office.py pack unpacked/ output.pptx`

**Critical substitution rules:**
- Replace `Lorem ipsum dolor` section headers → actual section titles
- Replace `Return Records Lorem ipsum dolor sit amet...` subheads → 1-sentence context statement
- Replace all `Lorem ipsum dolor sit amet: Lorem ipsum...` bullets → real content bullets
- Replace `$0`, `0%`, `$00,000`, `00%` → real financial figures
- Replace `Item #1`–`#5` in tables → real row labels
- Replace `Service #1`–`#8` in hub diagram → real service/product names
- Footer: keep `Copyright © [YEAR] Return Records Retail & Entertainment LLC. All Rights Reserved`
- Footer: keep `Internal and Confidential - Internal Use Only`
- Slide numbers: keep as-is (they auto-number in the template)

### Step 7 — QA

```bash
# Text check
python3 scripts/office.py text output.pptx | grep -iE "lorem|ipsum|\bTODO|\[insert|0\.00|00,000"
```

Fix any placeholders that survived. Then convert to images and inspect visually:

```bash
python3 scripts/office.py pdf output.pptx
pdftoppm -jpeg -r 150 output.pdf slide
```

View each slide image. Check for:
- No lorem ipsum remaining
- Numbers are real and formatted consistently
- Slide titles match the narrative arc
- No text overflow or truncation
- Charts/icons visible (they carry over from template)

### Step 8 — Export PDF (Optional)
If the user wants a PDF alongside the PPTX:

```bash
python3 scripts/office.py pdf output.pptx
```

Copy final files to `outputs/` and give the finished files to Jonathan.

---

## Output Naming Convention
- PPTX: `Return_Records_[Topic]_Business_Case.pptx`
- PDF: `Return_Records_[Topic]_Business_Case.pdf`

---

## Common Business Case Types for Return Records

| Case Type | Key Slides to Prioritize |
|-----------|--------------------------|
| New artist signing | 2, 3, 7, 9, 12, 13 |
| Live events / venue deal | 2, 5, 7, 8, 10, 12, 13 |
| Brand partnership | 2, 3, 8, 9, 11, 12 |
| Distribution strategy | 2, 4, 6, 7, 9, 12, 13 |
| Platform / tech investment | 2, 3, 5, 7, 9, 10, 12, 13 |
| Publishing deal | 2, 3, 7, 9, 12 |
| Sponsorship proposal | 2, 8, 9, 10, 11, 12 |

---

## Reminders
- Always use the template — never build slides from scratch
- Always include real research (web search Step 1 is mandatory)
- Always include at least one financial table or KPI slide
- Keep total deck to 10–14 slides unless otherwise requested
- Tone: professional, data-driven, concise — matches Jonathan's operating style
