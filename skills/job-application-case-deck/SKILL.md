---
name: job-application-case-deck
description: >
  Build polished, company-branded interview case study decks from a single prompt. 
  Use this skill whenever Jonathan (or any user) needs to: create a case deck for a job interview, 
  answer a take-home case question, demonstrate problem-solving for an employer, or build an 
  AI/change management interview presentation. Trigger on phrases like "build me a case deck", 
  "I have an interview case", "create a business case presentation for [company]", 
  "I need a deck for my interview at [company]", "case study presentation", or any request 
  that combines a company name + problem + presentation. This skill researches company branding, 
  structures the case, and produces a production-ready branded PPTX. ALWAYS use this skill when 
  an interview case deck is requested — do not build slides manually without it.
---

> **Works in every tool.** Paths are relative to this skill folder or to the current workspace.
> `inputs/` holds files Jonathan supplies, `work/` holds scratch files and `outputs/` holds finished files.
> Create them if they are missing. If an input file is not there, ask Jonathan for it rather than inventing its contents.

# Job Application Case Deck Builder

Transforms a one-line problem prompt into a polished, company-branded PowerPoint case deck. Modeled after a real Capital One product case interview deck — use it as the design and structural standard.

---

## Input Template

Every case deck starts from this intake form (ask the user if any field is missing):

```
Company:  [Company name]
Problem:  [One-sentence problem statement]
Solution: [One-sentence proposed solution]
Colors:   [Auto-search if not provided]
Font:     [Auto-search if not provided]
Logo:     [Auto-search for .PNG or .SVG if not provided]
```

If Colors, Font, or Logo are missing — **research them using web search before proceeding.**

---

## Phase 1: Brand Research

Before writing any slide content, search the web for:

1. **Primary brand colors** — Search: `"[Company] brand colors hex"` or `"[Company] brand guidelines"`
2. **Primary font** — Search: `"[Company] brand font"` or `"[Company] typography guidelines"`
3. **Logo URL** — Search: `"[Company] logo PNG transparent"` — find a direct, publicly accessible URL
4. **Company context** — Search: `"[Company] AI strategy"` or `"[Company] digital transformation"` — use to sharpen problem framing

Record findings in this block before building:

```
PRIMARY_COLOR:    [dark navy/brand color, no #]    e.g. 002E51
SECONDARY_COLOR:  [medium brand tone, no #]         e.g. 013E5B
ACCENT_COLOR:     [highlight/CTA color, no #]       e.g. CD2427
LIGHT_BG:         [light sidebar/panel color, no #] e.g. EFEEEE
BODY_TEXT_COLOR:  [muted text color, no #]          e.g. 595959
FONT_FACE:        [font name]                       e.g. Helvetica
LOGO_URL:         [direct URL to PNG or SVG]
```

---

## Phase 2: Case Structure

Build the deck using this **6-slide structure** (modeled on the Capital One reference deck):

| # | Slide | Layout Style | Purpose |
|---|-------|-------------|---------|
| 1 | Cover | Dark full-bleed left panel + white right | Company, case title, candidate name, date |
| 2 | Strategic Opportunity | Light sidebar + 5-point icon grid | Why this partnership/solution creates value |
| 3 | Key Risks & Mitigation | Light sidebar + numbered row list | 4 risks, each with a red number badge + mitigation |
| 4 | Financial Model & ROI | White + data table + key findings | Segment-level model with assumptions + KPIs |
| 5 | Revenue Opportunities | White + 3-column icon cards | 3 cross-sell/expansion pathways (01, 02, 03) |
| 6 | Close | Dark full-bleed + centered logo | Company logo centered on brand background |

> **Note:** The Capital One deck is deliberately lean — 6 focused slides beats 10 padded ones. Prioritize depth over slide count.

---

## Phase 3: Slide-by-Slide Design Spec

All slides use **LAYOUT_WIDE** (`13.33" × 7.5"`), matching the Capital One EMU dimensions (`18288000 × 10287000`).

### Global Elements (Every Slide)

- **Left sidebar strip**: thin vertical rectangle, `0.2"` wide, full slide height, filled `LIGHT_BG` — gives every content slide a consistent left-edge anchor
- **Header bar**: top-right label with company name + slide title in `BODY_TEXT_COLOR`, `Helvetica`, `10–11pt`, right-aligned at `x≈1.0, y≈0.15`
- **Slide number**: bottom-center, `BODY_TEXT_COLOR`, `10–11pt`
- **Logo (small)**: top-left on cover/close slides; top-right at `~0.4"h` on content slides as a watermark
- **Font**: `Helvetica Bold` for titles, `Helvetica` for body. Fallback: `Arial Bold` / `Arial`

---

### Slide 1 — Cover

**Layout**: Split — left ~47% dark, right ~53% white

```
LEFT PANEL (x:0, w:6.25", full height):
  - Background: PRIMARY_COLOR (solid fill)
  - Company logo: white version, centered vertically, x≈0.4", w≈2.5"

RIGHT PANEL (x:6.25", w:7.08", full height):
  - Background: FFFFFF
  - Date: top of panel, BODY_TEXT_COLOR, 11pt
  - Title: PRIMARY_COLOR, Helvetica Bold, 36–40pt, bold, mid-panel
  - Subtitle/case label: BODY_TEXT_COLOR, 14–16pt, below title
```

---

### Slide 2 — Strategic Opportunity

**Layout**: Left sidebar + content area with 5 icon-checkmark rows

```
LEFT SIDEBAR (x:0, w:0.2", full height): LIGHT_BG fill
CONTENT AREA (x:0.5" to 12.8"):
  - Slide title: "Strategic Opportunity", BLACK, Helvetica, 28pt, bold
  - Subtitle: one-line insight, BODY_TEXT_COLOR, 11pt
  - 5 ROWS (evenly spaced vertically):
      Each row:
        - Red checkmark or icon: ACCENT_COLOR, ~0.3" square, left-aligned
        - Section header: SECONDARY_COLOR or BLACK, 13pt bold
        - 1–2 line description: BODY_TEXT_COLOR, 10–11pt, indented
```

Use `react-icons/md` → `MdCheckCircle` or `FaCheck` (rendered in ACCENT_COLOR) as the row icon.

---

### Slide 3 — Key Risks & Mitigation

**Layout**: Left sidebar + numbered risk rows, two-column per row

```
LEFT SIDEBAR (x:0, w:0.2", full height): LIGHT_BG fill
HEADER:
  - Slide title: BLACK, 28pt bold
  - Subtitle: BODY_TEXT_COLOR, 11pt italic

4 RISK ROWS (evenly distributed y:1.4" to y:6.8"):
  Each row:
    LEFT CELL (x:0.3", w:4.2"):
      - Number badge: bold ACCENT_COLOR circle or square, ~0.35"
      - Risk label: BLACK, 14pt bold, inline with badge
    RIGHT CELL (x:4.7", w:8.0"):
      - Mitigation text: BODY_TEXT_COLOR, 10–11pt
    Divider line: thin LIGHT_BG line between rows
```

---

### Slide 4 — Financial Model & ROI

**Layout**: White background, full-width data table + key findings column

```
HEADER:
  - Slide title: BLACK, 28pt bold
  - Subtitle: BODY_TEXT_COLOR, 11pt

DATA TABLE (x:0.3", y:1.4", w:8.5", rows: header + 4 data rows):
  - Header row: PRIMARY_COLOR fill, WHITE text, bold, 10pt
  - Data rows: alternating WHITE / very light gray (F9F9F9), 10pt
  - Columns: Segment | Population | Merchant Spend Before/After | Card Spend Before/After | Revenue | Cost | Net Profit
  - Column widths: proportional; numeric cols ~0.9", label cols ~1.2"
  - Bold totals row

ASSUMPTIONS BOX (below table, x:0.3", small text):
  - Label "Assumptions:" BODY_TEXT_COLOR bold, 9pt
  - Bulleted list, BODY_TEXT_COLOR, 9pt

KEY FINDINGS (right column x:9.0", y:1.4", w:4.0"):
  - Header: "Key Findings", PRIMARY_COLOR, 13pt bold
  - 4 bullet points: BODY_TEXT_COLOR, 10pt
  - Stat callout: large ROI number (e.g. "3,100% ROI"), ACCENT_COLOR, 28–32pt bold
```

---

### Slide 5 — Revenue Opportunities

**Layout**: Left sidebar + 3 equal-width image/icon cards

```
LEFT SIDEBAR: LIGHT_BG as before
HEADER:
  - Slide title: BLACK, 28pt bold  
  - Subtitle: BODY_TEXT_COLOR, 11pt

3 CARDS (equal width ~3.8", x: 0.5 / 4.5 / 8.5", y:1.6", h:5.0"):
  Each card:
    - Background image (relevant photo) OR solid LIGHT_BG fill
    - Number label: "01" / "02" / "03", ACCENT_COLOR, 18pt bold, top-left of card
    - Card title: BLACK or WHITE (contrast against bg), 14pt bold
    - Description: BODY_TEXT_COLOR, 10pt, 3–4 lines
```

For background images: use `web_search` to find relevant royalty-free image URLs (Unsplash) per card topic. If no suitable URL found, use `LIGHT_BG` solid fill with an icon instead.

---

### Slide 6 — Close

**Layout**: Dark full-bleed, company logo centered

```
BACKGROUND: PRIMARY_COLOR (full slide fill)
LOGO: color version of company logo, centered (x≈4.5", y≈2.8", w≈4.0", h≈1.8", sizing: contain)
Optional tagline: WHITE, 12pt, centered below logo
```

---

## Phase 4: Build the PPTX

### Setup

```bash
mkdir -p work outputs
npm install -g pptxgenjs react react-dom react-icons sharp 2>/dev/null || true
```

### Critical Code Rules

Follow all rules in the PptxGenJS documentation, or the pptx skill if this tool has one. Key pitfalls to avoid:

- **NEVER use `#` with hex colors** — use `"CD2427"` not `"#CD2427"`
- **NEVER share option objects** between `addShape`/`addText` calls — use factory functions: `const makeShadow = () => ({...})`
- **Use `LAYOUT_WIDE`** (`13.33" × 7.5"`) — this matches the Capital One deck dimensions
- **No accent underlines under titles** — use whitespace and color contrast instead
- **No decorative full-width bars** — the left sidebar strip is the only structural element

### Logo Handling

```javascript
// Primary: use researched URL
slide.addImage({ 
  path: LOGO_URL, 
  x: 8.5, y: 0.15, w: 1.8, h: 0.5, 
  sizing: { type: 'contain', w: 1.8, h: 0.5 } 
});

// Fallback: if URL fails, render company name as styled text
slide.addText(COMPANY_NAME, { 
  x: 8.5, y: 0.2, w: 4.5, h: 0.4, 
  fontSize: 13, bold: true, color: PRIMARY_COLOR, align: 'right' 
});
```

### Icon Generation

```javascript
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");

async function iconToBase64Png(IconComponent, color, size = 256) {
  const svg = ReactDOMServer.renderToStaticMarkup(
    React.createElement(IconComponent, { color: `#${color}`, size: String(size) })
  );
  const pngBuffer = await sharp(Buffer.from(svg)).png().toBuffer();
  return "image/png;base64," + pngBuffer.toString("base64");
}
```

---

## Phase 5: QA

```bash
python3 scripts/office.py pdf output.pptx
rm -f slide-*.jpg
pdftoppm -jpeg -r 150 output.pdf slide
ls -1 "$PWD"/slide-*.jpg
```

View every slide image and verify:
- [ ] Cover split is visually clean — no color bleed between panels
- [ ] Left sidebar strip is consistent across all content slides
- [ ] No text overflow — especially in the financial table (slide 4)
- [ ] Logo renders on both cover and close slides
- [ ] Numbered badges (slide 3) are crisp and legible
- [ ] Card layout (slide 5) is evenly spaced with no overlap
- [ ] Slide numbers present on all content slides
- [ ] No leftover placeholder text (`grep -i 'lorem\|TODO\|\[insert'`)

Fix issues, regenerate PDF, re-verify. Stop after one fix cycle unless new visible defects appear.

---

## Output

- File: `outputs/[Company]_Case_Deck_[YYYY-MM-DD].pptx`
- Present to Jonathan as a file
- Confirm: "Your [Company] case deck is ready — 6 slides, branded in [PRIMARY_COLOR] with [FONT_FACE]."

---

## Reference: Capital One Design Tokens

Exact values extracted from the model deck — use as calibration for any company:

| Token | Value | Usage |
|-------|-------|-------|
| `PRIMARY_COLOR` | `002E51` | Cover/close backgrounds, header text |
| `SECONDARY_COLOR` | `013E5B` | Section headers, icon accents |
| `ACCENT_COLOR` | `CD2427` | Risk numbers, checkmarks, stat callouts |
| `LIGHT_BG` | `EFEEEE` | Left sidebar strip, panel backgrounds |
| `BODY_TEXT_COLOR` | `595959` | All body/description text |
| `FONT_FACE` | `Helvetica Bold` / `Helvetica` | Headers / body |
| `SLIDE_LAYOUT` | `LAYOUT_WIDE` (13.33" × 7.5") | All slides |

---

## References

- PPTX creation patterns: the PptxGenJS documentation, or the pptx skill if this tool has one
- PPTX design rules: the pptx skill if this tool has one
- Model deck: `Capital_One_Bank_Product_Case_Interview.pptx` (6 slides, LAYOUT_WIDE, Helvetica, split cover)
