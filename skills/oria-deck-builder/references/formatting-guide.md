# Oria Formatting Guide

## Page Description Format

The Page Description tells Oria how to structure the slide. Focus on layout and element
placement — not colours, icon details, or decorative styling.

| Element | What to include |
|---------|-----------------|
| **Layout type** | e.g., "Two-column layout", "Three-tile row", "Split layout — left text, right chart" |
| **Element placement** | Where each major element sits — use clear spatial language |
| **Chart presence** | If the slide has a chart, mention its type and position (detail goes in Page Charts) |
| **Icons / illustrations** | Only for Standard or Visually Rich style — write "add relevant icons" or "add relevant illustrations in [style]" |
| **Semantic colour cues** | Only when colour carries meaning — e.g., "use red to indicate the underperforming metric" |

**What NOT to include:**
- Hex codes for general styling (Oria picks from template)
- Descriptions of what icons should look like (Oria reads context and chooses)
- Complex backgrounds, gradients, or layered textures
- Overlapping element instructions (e.g., "text over a background illustration")

**Illustration tip:** Oria works slide by slide. If the broader topic isn't obvious from
the slide's own text (e.g., it says "operational efficiency" but the presentation is about
Oil & Gas), describe what the illustration should show rather than just "add relevant
illustration" — e.g., "add a relevant illustration of a refinery control room in isometric style."

### Page Description examples

**Strict style:**
```
Layout: Two-column layout. Left column carries text with a header and four bullet points.
Right column carries a clustered bar chart as the primary visual.

No icons, no illustrations.
```

**Standard style:**
```
Layout: Three-row layout. Each row has a bold principle name and a one-line description.
Add relevant icons next to each row to aid comprehension.
```

**Visually Rich style:**
```
Layout: Split layout — left half carries a headline and three supporting bullet points.
Right half is reserved for a relevant illustration in isometric style depicting a
wealth management advisor reviewing a client portfolio dashboard — the slide text is
generic, so the illustration needs to anchor it to the financial services context.
```

---

## Page Content Format

Page Content gives Oria the actual text with positioning hints using bold bracket labels.

**Common positioning labels:**
- `**[Top, section header]**` — slide title or section name
- `**[Left column]**` / `**[Right column]**` — side content blocks
- `**[Column 1]**` / `**[Column 2]**` / `**[Column 3]**` — multi-column layouts
- `**[Centre, large, bold]**` — hero headline
- `**[Centre highlight box]**` — callout or key statistic
- `**[Bottom — callout]**` — closing hook or CTA
- `**[Bottom-left, small text]**` / `**[Bottom-right, small text]**` — speaker name, date

**Rules:**
- Don't add colour cues to labels unless semantically meaningful (write `**[Left column]**`,
  not `**[Left column — green accent]**`)
- Use `**Bold**` for section headers within content blocks
- Use bullet points (`•`) for lists
- Use quote marks for direct quotes or key soundbites
- Wrap key stats in `**[Centre highlight box]**` for maximum impact

### Page Content example

```
**[Top, section header]**
Why Pricing Deserves More Attention in Fintech

**[Left column]**
**Telco & Retail: Pricing Maturity**
• Board-level discipline with dedicated teams
• 1% price improvement = 11% operating profit lift
• Real-time competitive monitoring

**[Right column]**
**Fintech & Wealth: The Gap**
• Fee structures set at launch, rarely revisited
• Limited price sensitivity measurement

**[Centre highlight box]**
10 bps fee misalignment on $100M AUM = $100K/year left on the table

**[Bottom — callout]**
"When was the last time your fee structure had a proper data-driven review?"
```

---

## Page Charts Format

Use this block when a slide includes a data chart. Contains four parts:
1. **Chart type** — bar, clustered bar, stacked bar, line, area, pie, donut, scatter,
   waterfall, combo, etc.
2. **Positioning** — where on the slide and relative size
3. **Labels and axes** — axis titles, data labels, legend placement, units
4. **Data** — actual values in a markdown table

Don't specify colours for chart series unless colour carries meaning. Oria applies the
template's palette automatically.

### Chart type reference

| Use case | Recommended chart type |
|----------|------------------------|
| Comparing values across categories | Clustered bar / horizontal bar |
| Showing composition (parts of a whole) | Stacked bar / donut / pie |
| Showing trends over time | Line / area |
| Showing a range and a target | Waterfall / bullet chart |
| Comparing two metrics per item | Combo (bar + line) |
| Showing distribution or correlation | Scatter / bubble |
| Single key number | Large stat / KPI tile (use Page Content instead) |

### Page Charts example

```
### Page Charts

**Chart: Clustered horizontal bar**
Position: right two-thirds of the slide, vertically centred
Size: large — primary visual element of this slide

Axis X: Maturity Score (0–100) | Axis Y: Capability Dimension
Data labels: on, outside end of bar
Legend: bottom-centre

Colours (semantic):
- Series "Telco & Retail": use green to indicate maturity
- Series "Fintech & Wealth": use red to indicate the gap

Data:
| Capability Dimension            | Telco & Retail | Fintech & Wealth |
|---------------------------------|----------------|------------------|
| Dedicated pricing team          | 85             | 20               |
| Competitive monitoring cadence  | 90             | 25               |
| Elasticity / sensitivity data   | 75             | 15               |
| A/B testing on pricing          | 70             | 10               |
| Board-level pricing review      | 80             | 30               |
```

---

## General Formatting Rules

- Every slide must have **Page Description AND Page Content** — Oria needs both
- Page Charts is **optional** — only include when the slide has a data chart
- Speech transcripts belong in your source document, never in the Oria deck
- Avoid raw markdown syntax inside Page Content and Page Charts (no `##`, no `---`) —
  they appear as literal characters on the slide
- Aim for **80–250 words per slide block** (description + content + charts combined)
  for best Oria results
- Never specify formatting in content labels unless colour is semantically meaningful
