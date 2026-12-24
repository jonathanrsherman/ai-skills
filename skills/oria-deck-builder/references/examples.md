# Full Worked Examples

---

## Strict Style — Slide with Text and Chart

```markdown
## SLIDE 5 — Pricing Maturity Gap: Where the Industry Stands

### Page Description (Oria Layout)
Layout: Split layout — left third carries text and a callout box, right two-thirds carries
a clustered horizontal bar chart as the primary visual.

No icons, no illustrations.

### Page Content

**[Top, section header]**
Pricing Maturity Gap: Where the Industry Stands

**[Left column — supporting text]**
Across five capability dimensions, Telco & Retail firms score 3–4x higher than their
Fintech & Wealth counterparts.

The gap is not about effort — it's about discipline and data infrastructure built over decades.

**[Left column — callout box]**
Closing this gap by even 50% could add 15–25 bps in annual net revenue per client.

### Page Charts

**Chart: Clustered horizontal bar**
Position: right two-thirds of the slide, vertically centred
Size: large — primary visual, dominant element

Colours (semantic):
- Series "Telco & Retail": use green to indicate maturity
- Series "Fintech & Wealth": use red to indicate the gap

Axis X: Maturity Score (0–100) | Axis Y: Capability Dimension
Data labels: on, outside end of bar
Legend: bottom-centre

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

## Standard Style — Slide with Icons

```markdown
## SLIDE 3 — Three Pillars of Our Strategy

### Page Description (Oria Layout)
Layout: Three-column layout. Each column has a header, a short description, and space for
an icon above the header.

Add relevant icons above each column header.

### Page Content

**[Column 1]**
**Operational Excellence**
Streamline processes, reduce waste, and deliver consistent results across all regions.

**[Column 2]**
**Customer Centricity**
Redesign the client journey around real-time feedback loops and outcome-based metrics.

**[Column 3]**
**Data-Driven Decisions**
Embed analytics into every decision layer, from pricing to product launches.

**[Bottom — key message]**
"Three pillars, one operating model."
```

---

## Visually Rich Style — Slide with Illustration

```markdown
## SLIDE 8 — The Future of Client Engagement

### Page Description (Oria Layout)
Layout: Split layout — left half carries a headline and three supporting points.
Right half is reserved for a relevant illustration in isometric style depicting a wealth
management advisor reviewing a client portfolio dashboard (the slide text alone is generic,
so the illustration description anchors it to the financial services context).

Add relevant illustration in isometric style on the right half — showing a wealth management
advisor reviewing a client portfolio dashboard.
Add relevant icons next to each supporting point on the left.

### Page Content

**[Top, section header]**
The Future of Client Engagement

**[Left column]**
**Hyper-Personalisation**
Every client receives a fee structure and reporting cadence tailored to their portfolio profile.

**Proactive Outreach**
Automated alerts trigger relationship manager actions before clients ask.

**Seamless Digital Experience**
A unified portal for onboarding, reporting, and communication — no more PDF attachments.
```

---

## FAQ

**Q: Do I need a STORYLINE.md file?**
No. Provide content in any form — a document, notes, bullet points, a previous deck's
speaker notes, or a structured slide-by-slide outline.

**Q: What if I don't know how many slides I need?**
Just provide the content and let Claude decide. Claude will propose a structure and await
your approval before building.

**Q: Should I specify colours in my instructions?**
Only if the colour carries meaning. "Use red to indicate underperformance" is useful.
"Use #2ecc71 for the bars" is not — Oria applies the template's colour palette automatically.

**Q: Should I describe what icons should look like?**
No. Oria reads the content context and selects appropriate icons. Just write "add relevant
icons" if you want them.

**Q: Can Oria generate charts from data in the slides?**
Yes. Use the `### Page Charts` block with chart type, axis labels, positioning, and a data
table. Oria will render the chart.

**Q: Why avoid complex backgrounds and overlapping elements?**
Oria produces fully editable PowerPoint slides. Overlapping elements mean Oria can't create
cleanly selectable objects. Keeping layouts flat ensures everything is individually editable.

**Q: Can I combine slides from multiple presentations in one Oria deck?**
Yes. Provide multiple content files or documents. Claude will process each, concatenate them
into a single `.pptx`, and label each slide by source presentation.

**Q: How many slides can fit in one Oria deck?**
No hard limit. A typical session is 10–30 slides. For very large decks (50+ slides),
consider splitting by presentation to keep Oria sessions manageable.

---

## Pre-Build Checklist

Before asking Claude to build an Oria deck, confirm you have:

- [ ] **Content** — in any form (structured slide outline, document, notes, bullet points)
- [ ] **Template `.pptx`** — one-slide branded file (Claude will search the folder if not
      explicitly provided)
- [ ] **Visual Style decision** — Strict, Standard, or Visually Rich (Claude will ask)
- [ ] *(If Visually Rich)* Illustration style preference
- [ ] *(Optional)* Target slide count
- [ ] *(Optional)* Presentation name and audience context

---

## Visual Style Reference

| Style | Icons | Illustrations | Colour instructions | Background |
|-------|-------|---------------|---------------------|------------|
| **Strict** | None | None | Only semantic | Solid / clean |
| **Standard** | "Add relevant icons" on appropriate slides | None | Only semantic | Solid / clean |
| **Visually Rich** | "Add relevant icons" liberally | "Add relevant illustration in [style]" on key slides | Only semantic | Solid / clean |
