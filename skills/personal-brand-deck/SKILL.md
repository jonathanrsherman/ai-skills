---
name: personal-brand-deck
description: >
  Build a polished personal brand deck for Jonathan Sherman — a digital "personal site" and brand book
  for job transitions, speaking gigs, and networking. ALWAYS use this skill when Jonathan asks to: create
  a personal deck, build a personal brand presentation, showcase his background, prepare a personal
  narrative deck, or document his accomplishments in slides. Trigger phrases: "make a deck about me",
  "personal brand book", "build a personal presentation", "showcase my experience", "speaker deck",
  "personal brand deck", "portfolio deck", "deck for job search", "personal portfolio", or any request
  to package Jonathan's background into a presentation. Reads project source files for authoritative facts,
  structures a narrative arc, runs the Slide Selector Engine to pick the right template slide for each
  section, builds via the PPTX toolchain, and exports a finished file. Never improvise facts or skip
  source-reading and template steps.
---

> **Works in every tool.** Paths are relative to this skill folder or to the current workspace.
> `inputs/` holds files Jonathan supplies, `work/` holds scratch files and `outputs/` holds finished files.
> Create them if they are missing. If an input file is not there, ask Jonathan for it rather than inventing its contents.

# Personal Brand Deck Builder

Produces a polished personal brand / "digital personal site" PPTX deck for Jonathan Sherman,
drawing on authoritative source documents and his PPTX template.

---

## Brand Identity

### Color Palette (STRICT — never substitute)

| Name | Hex | Primary Use |
|------|-----|-------------|
| **Blue** | `#1A428E` | Slide titles (ALL CAPS), primary headers, chevron fills, key accents |
| **Light Blue** | `#6589BE` | Numbered step labels, secondary sub-headers, icon fills, active items |
| **Aqua Blue** | `#335183` | Tertiary accent, alternating element fills, divider lines |
| **Gray** | `#4B4B4B` | Body text, descriptions, all supporting copy |
| **Black** | `#000000` | Large stat callouts (60–80pt numbers), bold emphasis, section titles |
| **White** | `#FFFFFF` | Content slide backgrounds; reversed text on dark/photo slides |

### Typography (STRICT — single typeface throughout)

**Font family: Cormorant Garamond — used for ALL text elements (headers, subheaders, body, captions, footers)**

| Element | Size | Weight | Color |
|---------|------|--------|-------|
| Slide title (ALL CAPS) | 44–54pt | Light / Regular | `#000000` or `#1A428E` |
| Section header | 28–36pt | SemiBold | `#1A428E` |
| Subheader / bold label | 18–22pt | Bold | `#1A428E` or `#000000` |
| Body paragraph | 14–16pt | Regular | `#4B4B4B` |
| Large stat callout (number) | 60–80pt | Bold | `#000000` |
| Stat description label | 12–14pt | Regular | `#4B4B4B` |
| Footer ("Jonathan Sherman \| Page N") | 10–11pt | Bold name + Regular pipe/page | `#000000` |
| Dark-slide / photo-overlay text | varies | Bold | `#FFFFFF` |
| Numbered step labels | 28–36pt | Light | `#6589BE` (active), `#4B4B4B` (inactive) |

**Critical rule:** Cormorant Garamond is the ONLY font. No fallbacks, no substitutions.
Every `<a:latin typeface="..."/>` in the XML must reference `Cormorant Garamond`.

---

## Template Reference

**File:** `Jonathan_Sherman_Presentation_Template.pptx`
**Upload path:** `inputs/Jonathan_Sherman_Presentation_Template.pptx`
**Total slides:** 64
**Dimensions:** Widescreen 16:9
**Footer pattern on all content slides:** `Jonathan Sherman  |  Page N` (bottom center)

### Section Divider Slides (Full-bleed photo + white ALL-CAPS text)

| Slide # | Text | Photo Subject | Use As |
|---------|------|---------------|--------|
| 1 | JONATHAN SHERMAN | Jonathan speaking at podium | Cover |
| 5 | OVERVIEW | Jonathan in WEF production control room | Section break |
| 22 | NUMBERS | Jonathan in a venue hallway | Numbers section break |
| 34 | FRAMES | Jonathan DJing / headphones close-up | Visual/frames section break |
| 64 | THANK YOU | Jonathan presenting at WEF stage | Closing / contact |

Never edit the photos or backgrounds on these slides.

### Full Slide Inventory — 64 Slides

| Slide | Layout Description | Capacity | Best Personal Brand Use |
|-------|--------------------|----------|-------------------------|
| 1 | Cover — full-bleed dark photo, white bold ALL-CAPS name centered | Name + optional tagline | Cover slide |
| 2 | TOC — numbered list (01–07) left, photo right, title top-left | 7 TOC items | Table of contents |
| 3 | Narrative + bullets — large title, opening paragraph, 5 bulleted items, photo upper-right | Intro paragraph + 5 bullets | Personal narrative / who I am |
| 4 | Two-column bullets — intro paragraph + 2 labeled sections × 4 bullets each | 8 bullets total | Dual competency breakdown |
| 5 | Section divider — OVERVIEW | — | Section break |
| 6 | Full-bleed text — single centered large paragraph | 1 long paragraph | Mission statement |
| 7 | Three-paragraph stack — 3 equal-weight body paragraphs | 3 paragraphs | Multi-role summary (e.g. WEF + Return Records + Consulting) |
| 8 | Intro + 4 bullets — opening paragraph, sub-header, 4 labeled bullets | 1 paragraph + 4 items | Single role deep-dive |
| 9 | Two-section bullets — intro paragraph + 2 sub-sections × 3 bullets | 2 topics × 3 items | Dual domain (e.g. WEF + Return Records) |
| 10 | Three-section bullets — 2 intro paragraphs + 3 labeled sub-sections | 3 topics | Extended role breakdown |
| 11 | Pull quote + 2 body paragraphs | Quote + 2 paragraphs | Brand philosophy quote |
| 12 | 4-item icon checklist — bold header + description per row | 4 items | Achievements, milestones |
| 13 | Intro paragraph + 4 labeled bullets | 1 intro + 4 items | Role highlights |
| 14 | 5-item gradient checklist — checkmark icons, blue-to-gray gradient | 5 items | Certifications, soft skills |
| 15 | 5-item checklist (right-aligned footer variant) | 5 items | Alternate cert/skill list |
| 16 | Narrative + 2 nested bullets | 1 paragraph + 2 sub-items | Focused accomplishment story |
| 17 | 4-step numbered process — large blue numbers left, vertical bar + description right | 4 steps | Career timeline phases |
| 18 | 6-paragraph dense text block | Up to 6 items | Full skills or experience list |
| 19 | 4-column category grid — ALL-CAPS column headers + 2 items per column | 4 categories | Technology stack by domain |
| 20 | 4-card grid with label + body | 4 cards | Partners, endorsers, testimonials |
| 21 | 5-item bulleted list + CTA/contact line | 5 items + 1 URL/CTA | Contact information slide |
| 22 | Section divider — NUMBERS | — | Numbers section break |
| 23 | 6-stat KPI grid — white card on photo, 2 columns × 3 rows, large bold numbers | 6 stats | Key metrics dashboard |
| 24 | 3-tier cards — title + range + description each, sidebar detail | 3 tiers | Role impact tiers |
| 25 | Mixed KPI — 2 large %, 3 smaller stat blocks | 5 mixed stats | Performance highlights |
| 26 | 2 paragraphs + 3 percentage callouts | 2 paragraphs + 3 stats | Data-backed narrative |
| 27 | 5-column 6-row financial table | Dense tabular | Detailed skill matrix |
| 28 | 2-column table + 6 narrative bullets | Table + prose | Experience inventory |
| 29 | 2-section deep dive — bullets + stats per section | 2 topics + sub-metrics | Side-by-side comparison |
| 30 | Year-over-year scale — Year 1/2/3/5 labels + descriptive text blocks | Growth narrative | Career growth trajectory |
| 31 | 2-col list table (item + amount) | 5 rows | Timeline, budget, deliverables |
| 32 | 2-col list table (source + total) | 5 rows | Revenue, outputs, results |
| 33 | Outlook + 5 analysis bullets | 5 bullet insights | Strategic forward-looking view |
| 34 | Section divider — FRAMES | — | Frames section break |
| 35 | 2-item feature cards — title + subtitle + long description | 2 featured items | Two major accomplishments |
| 36 | 3-card photo grid — image + stat + label + description | 3 feature cards | Three highlighted achievements |
| 37 | 4-item feature list — left label + right description | 4 items | Capabilities or experience areas |
| 38 | 4-item feature list (alternate positioning) | 4 items | Alternate of slide 37 |
| 39 | Single full-page statement paragraph | 1 declaration | Personal brand statement |
| 40 | 4-row paired label+description | 4 topics × 2 sub-items | Internship list, early career |
| 41 | Intro paragraph + 3 bullets | 3 items | Quick-hit highlights |
| 42 | 5-item numbered list — number + title + description + tag | 5 items | Chronological career timeline |
| 43 | 5-item numbered list (alternate footer) | 5 items | Alternate of slide 42 |
| 44 | Quote-style headline — single bold statement centered | 1 declaration | Section callout |
| 45 | 8-item two-column short list | 8 items | Quick skills / tools |
| 46 | 10-item two-column list | 10 items | Expanded tools list |
| 47 | 12-item three-column list | 12 items | Large skill inventory |
| 48 | 16-item four-column list | 16 items | Comprehensive tech stack |
| 49 | 21-item dense list | 21 items | Full certifications/tools |
| 50 | Blank content slide | — | Custom/flex use |
| 51 | 6-item single-column list + companion description text | 6 items | Curated skill subset |
| 52 | 4-col header + 4-item paired descriptions | 4 categories × 4 items | Skills by category |
| 53 | 5-item icon-row list — icon + title + long description | 5 items | Internship orgs, partnerships |
| 54 | 3-item two-column mixed list | 3 items | Quick 3-point summary |
| 55 | Multi-column pricing/data grid | Dense tabular | Detailed breakdown table |
| 56 | 4-item vertical accordion — bold header + long body | 4 deep items | Per-role deep dive |
| 57 | 7-item paragraph list | 7 items | Expanded narrative bullets |
| 58 | Blank slide | — | Custom |
| 59 | 6-item two-column list | 6 items | Compact skill set |
| 60 | 8-item two-column capitalized list | 8 items | Employer or org name list |
| 61 | 1 intro + 6 labeled sub-bullets + 1 closing label | 6 items | Deep expertise with context |
| 62 | **5-step chevron timeline** — blue (#1A428E) to black gradient arrows, icon drops above + below each step | 5 steps | Career phases, education arc, roadmap |
| 63 | 6-item paired list + 6 secondary tags | 6 items + tags | Roles + outcomes paired |
| 64 | Closing — full-bleed photo, THANK YOU, CONTACT + email + phone | Contact info | Closing slide (already complete) |

---

## Source Documents (Always Read Before Writing Content)

| File | Extract |
|------|---------|
| `inputs/Jonathan_Sherman_s_Resume.docx` | All roles, dates, metrics, skills, certs, education |
| `inputs/Jonathan_Sherman_-_LLM_Personalization_and_Writing_Assistant__v2_.docx` | Voice, tone, self-description |
| `inputs/Jonathan_Shermans_Email_Correspondence.pdf` | Communication style |
| `inputs/World_Economic_Forum_Report.pdf` | WEF context, enterprise AI framing |

```bash
pandoc -t plain inputs/Jonathan_Sherman_s_Resume.docx
```

---

## Pre-loaded Key Facts (Authoritative — Use Exact Figures)

### Current Roles & Identity
- Digital Success Partner @ World Economic Forum (June 2023–Present) | New York, NY
- CEO & Founder @ Return Records (June 2021–Present) | New York, NY
- Top Secret Security Clearance, U.S. Department of Defense (June 2017)
- Contact: jonathan.r.sherman@gmail.com | (301) 335-2794

### Education
| Degree | School | Year |
|--------|--------|------|
| M.S. Technology Management + Grad Cert Global Competitive Intelligence | Georgetown University | Summer 2024 |
| B.A. International Relations | American University, School of International Service | December 2013 |
| Certificate, International Diplomacy | SOAS, University of London | May 2013 |

### Verified Metrics by Employer
**WEF:** 5K+ participants · 30+ AI agents · 1K+ inquiries resolved · 400+ beta AI versions · 200+ trained · 150+ design calls · 1.1K+ Salesforce migrations · **40M+ viewers / 150M+ impressions** (AM2026 livestream)

**Return Records:** 200+ demo submissions reviewed · 50+ albums · **3M+ streams** · 2 songwriting camps (800+ applicants) · 15 interns / 400+ applicants · 40+ sponsors · 70+ artists (250K monthly listeners, 1M+ followers) · **50+ events / 7.2K+ attendees / $300K+ revenue / 8.7M+ impressions**

**Deloitte:** 60% of music industry advised · **$800K** assessment secured · **$600K+** investments · **700+ practitioners / 10 countries** (Music Practice) · **$250K+** royalty system investment · **$50M** gov't award

**Booz Allen:** **$4B+** DoD IT audited · **30,000+ devices** covered

**SoundExchange:** 13,000+ works analyzed · 59M+ works migrated

### Certifications
ITIL v.3 2011 (Aug 2017) · Business Chemistry Facilitator (Jun 2019) · Agile/Scrum Master (Oct 2019) · UC Berkeley Effective Writing (Oct 2024)

### Memberships
Recording Academy Professional Member (Jun 2022) · Toastmasters International Club Officer (Jun 2024)

### Internships (8)
Michaud (2010) · Pingree (2011) · Commerce/ITA (2012) · Woodrow Wilson Center (2012) · State Dept/NEA (2012) · UNRWA (2013) · USTR/EOP (2013) · The Trade Partnership (2014)

---

## Deck Architecture — 14-Slide Output

| Output Slide | Section | Source Template Slide | Content |
|-------------|---------|----------------------|---------|
| 1 | Cover | 1 | JONATHAN SHERMAN + tagline (add text box below name) |
| 2 | Table of Contents | 2 | 7 section labels with page references |
| 3 | Personal Narrative | 3 | Brand paragraph + 5 defining career attributes |
| 4 | World Economic Forum | 8 | Role intro + 5 metric-led impact bullets |
| 5 | Return Records | 9 | Label overview + 2×3 bullet split (reach / revenue) |
| 6 | Consulting Era | 7 | Deloitte + Booz Allen summary in 3 paragraphs |
| 7 | Career Timeline | 62 | 5 chevron steps: Early Gov → Consulting → Music-Tech → Enterprise AI |
| 8 | Key Metrics | 23 | 6 stats: 40M+ · $300K+ · 3M+ · 700+ · 5K+ · $800K |
| 9 | Education | 17 | 3 degrees as numbered items |
| 10 | Certifications | 14 | 5 certs/memberships as checklist |
| 11 | Internships | 53 | Top 5 internships as icon-row items |
| 12 | Technology Stack | 19 | 4-column grid: AI Tools · CRM/ERP · Data/BI · Dev/Music |
| 13 | Brand Statement | 39 | Pre-written single-paragraph declaration |
| 14 | Contact | 64 | Already complete — keep as-is |

---

## Slide Selector Engine

When the outline changes — or when Jonathan requests a custom deck with different sections —
use this decision framework to pick the right template slide for each section. Never guess
or default to a previously used slide. Work through the three questions in order.

---

### Question 1 — What is the primary content type?

| Content Type | Signal Words / Patterns | Go To |
|---|---|---|
| **Stats / numbers** | metrics, numbers, KPIs, reach, revenue, count, total, earned, generated | → Q2-A |
| **Narrative / prose** | story, background, who I am, mission, statement, overview, summary | → Q2-B |
| **List — short items** | skills, tools, tech, certifications, memberships, buzzwords, tags | → Q2-C |
| **List — rich items** | roles, experience, internships, partners, orgs (each needs title + description) | → Q2-D |
| **Timeline / sequence** | career path, phases, journey, progression, roadmap, steps, history | → Q2-E |
| **Table / matrix** | comparison, breakdown, side-by-side, grid, rows and columns | → Q2-F |
| **Feature / showcase** | highlight, achievement, project, product, award, campaign, accomplishment | → Q2-G |
| **Quote / declaration** | quote, philosophy, belief, statement, manifesto, one-liner | → Q2-H |
| **Contact / CTA** | contact, reach out, connect, email, phone, sign up | Slide 21 or 64 |
| **Section break** | chapter title, divider, transition between major topics | Slides 5, 22, 34 (pick by photo context) |
| **Cover** | first slide, title page | Slide 1 |
| **Table of contents** | agenda, contents, overview, sections | Slide 2 |

---

### Question 2A — Stats / Numbers: How many stats and what format?

| Situation | Template Slide |
|---|---|
| 6 standalone stats (each a big number + short label) | **23** — 2×3 KPI grid on photo background |
| 5 mixed stats (2 large + 3 supporting) | **25** — mixed KPI layout |
| 3 percentage or ratio callouts embedded in narrative | **26** — 2 paragraphs + 3 % callouts |
| Stats organized into 3 tiers or categories | **24** — 3-tier card layout |
| Stats woven into a two-section analysis | **29** — 2-section deep dive with sub-metrics |
| Dense financial or tabular data (5–6 rows, 4+ columns) | **27** or **55** |

---

### Question 2B — Narrative / Prose: How many paragraphs and how much structure?

| Situation | Template Slide |
|---|---|
| 1 opening paragraph + 5 attribute bullets + photo | **3** — narrative with bullets |
| 1 paragraph + 4 specific labeled bullets | **8** — intro + 4 bullets |
| 1 long undivided paragraph (mission / brand essay) | **6** — full-bleed text |
| 1 full-page declaration (no bullets) | **39** — single statement |
| 2 parallel topics, each with 3 bullets | **9** — two-section bullets |
| 3 equal-weight paragraphs (e.g. 3 different roles) | **7** — three-paragraph stack |
| 3 topics each with a labeled sub-list | **10** — three-section bullets |
| 1 intro paragraph + 2 nested sub-bullets | **16** — narrative + nested |
| 5 strategic insight bullets (forward-looking) | **33** — outlook analysis |

---

### Question 2C — List (Short Items): How many items?

| Item Count | Template Slide |
|---|---|
| 3–5 items, each needs bold header + 1-line description | **12** (4 items) or **14/15** (5 items checklist) |
| 6 items, single column + companion context | **51** |
| 6 items, two-column compact | **59** |
| 8 items, two columns | **45** |
| 8 items, capitalized (org/employer names) | **60** |
| 10 items, two columns | **46** |
| 12 items, three columns | **47** |
| 16 items, four columns | **48** |
| 21 items, dense single list | **49** |
| 4 categories with grouped sub-items | **19** — 4-column category grid |
| 4 categories × 4 paired items | **52** |

---

### Question 2D — List (Rich Items): How many items and how much detail per item?

| Situation | Template Slide |
|---|---|
| 4 items — each has a bold label + 2-line description | **37** or **38** |
| 4 items — each has date/tag + paragraph | **56** — accordion layout |
| 5 items — icon + title + long description (orgs, internships) | **53** |
| 5 items — number + title + description + date tag | **42** or **43** |
| 6 items — paired (item + outcome/tag) | **63** |
| 7 items — each a short paragraph | **57** |
| 4 rows × 2 sub-items each | **40** — paired label-description |
| 4 cards with label + body (partners, testimonials) | **20** |
| 2 featured items with subtitle + long description | **35** |
| 3 featured items with photo + stat + description | **36** |

---

### Question 2E — Timeline / Sequence: How many steps and what kind?

| Situation | Template Slide |
|---|---|
| 5 phases with icons and descriptions above/below | **62** — chevron timeline ← **primary timeline slide** |
| 4 sequential steps with numbered labels + descriptions | **17** — numbered process |
| Year-over-year progression (Y1, Y2, Y3, Y5) | **30** — growth scale |
| 5 chronological roles with date tags | **42** or **43** |

---

### Question 2F — Table / Matrix: What structure?

| Situation | Template Slide |
|---|---|
| 4-column category comparison grid | **19** |
| 2-column item+value list (5 rows) | **31** or **32** |
| 5-column 6-row full matrix | **27** |
| 2-column table + supporting bullets | **28** |
| Multi-column pricing/tier breakdown | **55** |

---

### Question 2G — Feature / Showcase: How many items and depth?

| Situation | Template Slide |
|---|---|
| 2 major accomplishments with full narrative | **35** |
| 3 achievements with photo + stat + label | **36** |
| 4 capabilities or areas with label + description | **37** |
| 1 single bold callout headline | **44** |
| 6 items with secondary tags | **63** |

---

### Question 2H — Quote / Declaration: Length and context?

| Situation | Template Slide |
|---|---|
| Pull quote + 2 supporting paragraphs | **11** |
| Single full-page brand statement (3–5 sentences) | **39** |
| One bold declarative sentence | **44** |

---

### Question 3 — Tie-Breaker: When two slides fit equally well

Apply these rules in order to break ties:

1. **Item count wins.** If one slide's capacity matches your item count exactly and another has slack, choose the exact fit.
2. **Avoid repeating layouts.** Never use the same template slide twice in one deck. If the best fit is already used, take the next-best option from the same Q2 branch.
3. **Photo context matters for section breaks.** Slide 5 = enterprise/WEF context. Slide 22 = events/music context. Slide 34 = creative/DJ context. Match to the section topic.
4. **Alternates for duplicates:** If Slide 37 is used, use 38 for the next 4-item list. If 42 is used, use 43. If 14 is used, use 15.
5. **Dense vs. scannable.** For audience = employers/recruiters: prefer visual layouts (23, 36, 62) over dense text (18, 49, 57). For audience = personal/family: prose and narrative layouts are fine.

---

### Slide Selection Checklist (Run Before Finalizing Any Deck)

Before moving to the build step, verify:

- [ ] Every section in the outline maps to exactly one template slide number
- [ ] No template slide number is used twice
- [ ] Item count in content matches (or is under) the slide's stated capacity
- [ ] At least one section break slide (5, 22, or 34) used if deck has 3+ major sections
- [ ] Slide 1 is always the cover; Slide 64 is always the closing
- [ ] Slide 2 used only if a Table of Contents is included
- [ ] Slide 62 (chevron timeline) used for any career/education sequence of 4–5 steps
- [ ] Slide 23 (KPI grid) used whenever there are 6 standalone numeric stats

---

### Step 1 — Read Sources
```bash
pandoc -t plain inputs/Jonathan_Sherman_s_Resume.docx
```
Confirm all metrics match Pre-loaded Key Facts above.

### Step 2 — Read PPTX Skill
If this tool has its own pptx skill, read it and its editing guide fully before touching any XML.

### Step 3 — Write Slide Content
Write complete text for all 14 slides. Rules:
- ALL-CAPS titles: 3–5 words
- Subheads: Title Case, 5–10 words
- Bullets: lead with the metric (`40M+ viewers at WEF Annual Meeting 2026`)
- Body: 2–3 sentences, active voice, Cormorant Garamond styling implied
- KPIs: `40M+` bold/large + `WEF Livestream Viewers` as smaller label
- Never invent or round metrics

### Step 4 — Unpack Template
```bash
cp inputs/Jonathan_Sherman_Presentation_Template.pptx work/
python3 scripts/office.py unpack work/Jonathan_Sherman_Presentation_Template.pptx work/template_unpacked/
```

### Step 5 — Assemble Output Deck
1. Copy `template_unpacked/` to `output_unpacked/`
2. Keep only the 14 source slides; remove all others from `ppt/slides/`
3. Update `ppt/presentation.xml` slide list to the 14 selected slides in deck order
4. Renumber slide files `slide1.xml`–`slide14.xml`; update all `_rels` references
5. Edit each slide XML to replace all placeholder text with real content from Step 3
6. **Font check:** every `<a:latin typeface="..."/>` → `Cormorant Garamond`
7. **Color check:** verify `<a:srgbClr val="..."/>` uses only palette hex values above
8. Footer: preserve `Jonathan Sherman | Page N` on each content slide; update N

### Step 6 — Pack, QA, Inspect
```bash
python3 scripts/office.py pack work/output_unpacked/ work/Jonathan_Sherman_Personal_Brand_Deck.pptx

# Content check
python3 scripts/office.py text work/Jonathan_Sherman_Personal_Brand_Deck.pptx | \
    grep -iE "lorem|ipsum|\bTODO|\[insert|00\+(?! *(years|months))|0\.00"

# Visual check
python3 scripts/office.py pdf work/Jonathan_Sherman_Personal_Brand_Deck.pptx work/
rm -f work/slide-*.jpg
pdftoppm -jpeg -r 150 work/Jonathan_Sherman_Personal_Brand_Deck.pdf work/slide
ls -1 work/slide-*.jpg
```

Inspect every image. Fix: overflow, overlaps, remaining placeholders, font/color deviations.

### Step 7 — Deliver
```bash
cp work/Jonathan_Sherman_Personal_Brand_Deck.pptx outputs/
```
give the finished files to Jonathan with the output path.

---

## Content Style Guide

- **Voice:** First-person narrative on bio slides; metric-forward on KPI slides; declarative on statement slides
- **Adjectives to avoid:** passionate, dynamic, innovative, thought leader, synergistic, results-oriented (show the result instead)
- **Verbs to use:** led, built, secured, produced, launched, designed, grew, deployed, advised, managed
- **Numbers:** Always include unit (M+, K+, $, %) — never write "millions" when "40M+" fits

---

## Pre-Written Personal Brand Statement (Slide 13 — Slide 39 Source)

> Jonathan Sherman is a systems-oriented operator and ecosystem architect at the intersection of enterprise AI, global institutions, and creative industries. As Digital Success Partner at the World Economic Forum and CEO of Return Records, he designs scalable systems — from AI agents serving 5,000+ global participants to music label operations generating 3M+ streams — connecting capital, technology, and culture into measurable outcomes. With a decade-plus career spanning Deloitte, Booz Allen Hamilton, the Department of Defense, and eight U.S. government and international internships, Jonathan brings enterprise rigor, creative range, and a Top Secret security clearance to every domain he enters.

---

## Output Naming
- PPTX: `Jonathan_Sherman_Personal_Brand_Deck.pptx`
- PDF (optional): `Jonathan_Sherman_Personal_Brand_Deck.pdf`
