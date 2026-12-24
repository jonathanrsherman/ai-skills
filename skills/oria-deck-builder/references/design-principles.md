# Slide Design Principles

Apply these principles when writing Oria instructions — both Page Description and Page
Content. **Only apply them when the user has not already specified their own layout or
content placement.** If the user has given explicit guidance on structure or placement,
follow their instructions exactly. These principles fill the gaps.

---

## Content and Structure

**Lead with the conclusion.**
State the key message first. Don't build up to an answer — the most important idea belongs
at the top of the slide, in the action title or first content block. Give the audience the
conclusion, then the supporting detail.

**One slide, one message.**
Each slide carries exactly one idea. If the content maps to two or three distinct messages,
write two or three slides. A crowded slide means nothing is remembered.

**Write action titles.**
The slide title should be a complete sentence stating what the audience should conclude —
not a topic label. *"Churn increased 12% in the SME segment"* beats *"Churn Analysis."*
The title is the most-read element on any slide; use it to state the conclusion, not the subject.

**Keep content non-overlapping and complete.**
Each bullet point or content block should cover a distinct idea. If two bullets say the
same thing in different words, combine them. If a key implication is missing, add it.

**Show data visually.**
When a slide has quantitative data, default to a chart rather than a table or data bullets.
Use: bar for comparison, line for trend, waterfall for change over time, scatter for
correlation. Add a `### Page Charts` block rather than listing numbers inline.

**Visual left, insight right.**
When combining a chart or illustration with explanatory text, put the visual element on
the left half and the text interpretation on the right. The eye processes the visual first
(left), then reads the meaning (right) — the audience gets evidence and conclusion
simultaneously.

---

## Layout and Visual Perception

**Put the most important content at the top.**
On text-heavy slides, readers scan the first line fully, then drift down the left margin.
The conclusion, headline finding, or key call to action belongs in the first text block —
not buried at the end.

**Size signals importance.**
The slide title should be the largest text element. Section headers should be larger than
body text. If one metric is the key takeaway, wrap it in a highlight box — not listed as
a peer bullet among five others.

---

## Writing Good Oria Instructions

### Page Description
- Name the layout type explicitly (two-column, three-tile row, split with chart, single headline)
- Describe where each element sits — use spatial language like "left third", "right half",
  "bottom strip"
- Don't specify colours unless they carry meaning (red = risk, green = on-track, amber = caution)
- Don't describe icon content — just write "add relevant icons" if the style calls for it
- Keep layouts flat: every element (text, chart, icon area, illustration) needs its own
  dedicated space on the slide
- No complex backgrounds: no gradient descriptions, no textured backgrounds, no
  "full-bleed image with text overlay"

### Page Content
- Use `**[Position label]**` tags consistently — Oria uses them to place elements
- Keep each content block focused: one header, then supporting bullets or body
- Use **bold** for section headers, `•` for lists, quote marks for soundbites
- Wrap key stats in `**[Centre highlight box]**` for maximum impact
- Keep text concise — slides frame a message, they don't replicate a document

### Page Charts
- Always specify the **chart type first** before the data
- Don't specify series colours unless colour carries meaning
- Use a **markdown table** for data — it's the clearest format for Oria to parse
- If a chart is a **supporting element** (not dominant), say so: "small supporting chart,
  bottom-right corner"
- Omit the Page Charts block entirely for slides with no charts — don't write it empty

### Oria Editability
- **One layer per region** — never place text on top of an illustration, or a chart on
  top of a background image
- **No complex gradient backgrounds**
- **Give every element its own space** — Oria can handle many elements per slide as long
  as each has a distinct, non-overlapping region
- **Separate decorative from functional** — if the slide's purpose is to show a chart,
  don't also ask for background illustrations
