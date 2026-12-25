---
name: adobe-presentation-creator
description: >
  Build presentations in the exact Adobe Summit Investor-Meeting visual language — signature Adobe
  red (#EB0F00), the rainbow-ribbon motif, Arial typography, dark big-number callout cards, clean
  financial tables, and red/magenta/blue audience pillars. ALWAYS use this skill when Jonathan wants
  to turn any content (ChatGPT output, voice notes, written bullets, a brief, or an outline) into an
  Adobe-styled deck. Trigger phrases: "make an Adobe deck", "Adobe Summit template", "format this into
  the Adobe deck", "put this in the Adobe style", "build slides in the Adobe template", "Adobe investor
  deck", "rainbow ribbon deck", or any request for a presentation matching the Adobe template. The
  skill maps content to the right Adobe slide archetype, builds native EDITABLE text (not flattened
  images), reuses the genuine Adobe ribbon and logo assets, and outputs a finished PPTX. Never
  hand-build Adobe slides from scratch when this skill is available.
---

> **Works in every tool.** Paths are relative to this skill folder or to the current workspace.
> `inputs/` holds files Jonathan supplies, `work/` holds scratch files and `outputs/` holds finished files.
> Create them if they are missing. If an input file is not there, ask Jonathan for it rather than inventing its contents.

# Adobe Presentation Creator

Turns any content into a presentation that matches the **Adobe Summit Investor Meeting** template —
same colors, fonts, ribbon motif, layouts, and flow — with **fully editable text**.

## Critical context (why this skill exists)

The original Adobe template (`Investor Meeting / Summit 2025`) is an **Adobe Express export**: every
headline, body line, stat, and table is **flattened into a PNG image**, not editable PowerPoint text.
You cannot "swap the text" in the original file — there are no text layers. This skill therefore
**recreates the design system natively** while reusing the genuine ribbon + Adobe-logo image assets,
so output is pixel-faithful to the brand AND every word is editable.

## Design system (locked — do not change)

| Token | Value |
|-------|-------|
| Signature red | `#EB0F00` |
| Dark card | `#111111` (near-black) |
| Accent blue | `#0854AD` | 
| Gradient magenta | `#BC0D73` |
| Ribbon coral / gold | `#FF645A` / `#FAAD00` |
| Grays | line `#D9D9D9`, body `#404040`, muted `#7E7E7E` |
| Header & body font | **Arial** |
| Fine print font | **Times New Roman** |
| Aspect ratio | 16:9 (13.33" × 7.5") |
| Footer | Adobe wordmark, bottom-left (content/section slides) |

**Visual rules:** dark backgrounds for title/section/closing (red + ribbon); white for content slides.
Cards are **flat — no drop shadows**. Bullets are native red (or pillar-colored), never unicode `•`
typed inline. Eyebrow labels are small-caps-feel ALL-CAPS in red above the title.

## Workflow

1. **Read the source content.** Accept anything: pasted text, ChatGPT output, voice transcript,
   bullets, a brief. Extract the narrative.
2. **Map content → slide types** (see catalog below). Lead with a `title`, use `section` dividers
   between major parts, vary content layouts (don't repeat one type), close with `closing`.
3. **Write a spec JSON** (schema below).
4. **Build:**
   ```bash
   python build_deck.py spec.json output.pptx
   ```
5. **QA** (required): convert to images and visually inspect.
   ```bash
   python3 scripts/office.py pdf output.pptx
   rm -f slide-*.jpg && pdftoppm -jpeg -r 100 output.pdf slide
   ```
   Check: text fits its box, no overflow, bullets render, footnotes clear the footer logo.
6. **Deliver** the PPTX (and PDF if asked) to Jonathan.

## Slide-type catalog

Each slide is one object in `spec["slides"]` with a `"type"`. Common fields: `title`, optional
`eyebrow` (red ALL-CAPS kicker), optional `footnote` (Times New Roman fine print).

| type | Use for | Required fields |
|------|---------|-----------------|
| `title` | Opening slide | `title`; opt `subtitle`, `date` |
| `section` | Speaker / part divider | `title`; opt `name`, `subtitle` |
| `content` | Title + bullet list | `title`, `bullets` (str or `{label,text}`) |
| `two_col` | Two parallel lists | `title`, `columns:[{heading,bullets}]` (2) |
| `three_pillar` | 3 audiences/strategies | `title`, `pillars:[{heading,bullets}]` (3) — red/magenta/blue |
| `stats` | Big-number callouts | `title`, `stats:[{value,label}]` (2–4 dark cards) |
| `table` | Financials / data | `title`, `rows:[[...]]`; opt `headers:[...]` |
| `callout` | Bold statement on dark band | `title`, `statement`; opt `bullets` |
| `closing` | Red endcard + Adobe logo | opt `title` |

### Spec example

```json
{
  "slides": [
    {"type":"title","title":"Investor Meeting","subtitle":"Summit 2025","date":"March 18, 2025"},
    {"type":"section","title":"Welcome","name":"Steve Day","subtitle":"SVP, Finance & IR"},
    {"type":"content","title":"Agenda","eyebrow":"TODAY",
      "bullets":[{"label":"Strategy","text":"Shantanu Narayen"},{"label":"Q&A","text":"Panel"}]},
    {"type":"table","title":"Q1 FY2025 Results","headers":["","Results","YoY"],
      "rows":[["Total Revenue","$5.71B","10%"],["Ending ARR","$17.63B","12.6%"]],
      "footnote":"Reconciliations in Appendix."},
    {"type":"stats","title":"Creativity is the new productivity","eyebrow":"ACROBAT",
      "stats":[{"value":"~650M","label":"Monthly active users"},{"value":"~3T","label":"PDFs"}]},
    {"type":"three_pillar","title":"How we win",
      "pillars":[{"heading":"Business","bullets":["Quick & easy apps"]},
                 {"heading":"Creative","bullets":["Power & precision"]},
                 {"heading":"Marketing","bullets":["Experience orchestration"]}]},
    {"type":"callout","title":"Our edge","statement":"Creativity & productivity for all",
      "bullets":["Product innovation","Routes to market","Global reach"]},
    {"type":"closing","title":"Thank you"}
  ]
}
```

## Content-mapping heuristics

- Numbers/metrics in the source → `stats` (2–4) or a `table` (5+ rows or multi-column).
- 3 audiences/segments/options → `three_pillar`. 2 parallel ideas → `two_col`.
- A single strong thesis → `callout`. A simple list → `content`.
- New speaker or major topic shift → insert a `section` divider first.
- Keep stat cards to **4 max**; keep table body to ~8 rows (split if longer).
- Headlines short; let bullets carry detail. Don't overfill — Adobe slides breathe.

## Assets (in `assets/`)

**Missing for now.** The three image files below could not be exported from Claude. Add them to `assets/` to get
the ribbon and logo. Until then the builder runs and uses plain red and white backgrounds.

- `title_ribbon.png` — full-bleed title background (red + ribbon, crop-marks cleaned)
- `section_ribbon.png` — right-side diagonal ribbon for dividers
- `adobe_logo.png` — Adobe wordmark (footer + closing endcard)

These carry the brand red baked in and are placed full-bleed, so they match seamlessly.

## Dependencies

```bash
pip install python-pptx Pillow
```
LibreOffice (`soffice`) + Poppler (`pdftoppm`) for PDF/image QA — already available via the pptx skill.
