---
name: oria-deck-builder
description: >
  Build Oria-ready PowerPoint instruction decks from any content source. Use this
  skill whenever the user wants to: create an Oria instruction deck, prepare slides
  for Oria's Text-to-Slide feature, turn a document/outline/notes into an Oria-ready
  PPTX, or build a branded presentation using Oria. Trigger on phrases like "create
  an Oria deck", "build me an Oria instruction file", "turn this into an Oria-ready
  PPTX", "I have my content — make it Oria-ready", "prepare this for Oria", or any
  mention of Oria's Text-to-Slide workflow. Also trigger when the user has a branded
  .pptx template and wants slide instructions built from raw content or documents.
  Always use this skill for Oria-related presentation tasks — don't try to handle
  them with the general pptx skill alone.
---

> **Works in every tool.** Paths are relative to this skill folder or to the current workspace.
> `inputs/` holds files Jonathan supplies, `work/` holds scratch files and `outputs/` holds finished files.
> Create them if they are missing. If an input file is not there, ask Jonathan for it rather than inventing its contents.

# Oria Deck Builder

Oria is a PowerPoint add-in that uses AI to design slides from plain-text instructions.
Its **Text to Slide** feature reads a structured text block per slide and builds a polished,
fully editable PowerPoint slide — picking colours, icons, and chart styles from the template.

**Your job:** Take the user's content (any form) and a branded template, and produce a
`.pptx` file where each slide holds the Oria instructions (Page Description + Page Content +
Page Charts). Oria then processes this deck to generate the real presentation.

**Key Oria rules to always keep in mind:**
- Never specify colours (Oria reads them from the template) — only use colour instructions
  when colour carries *meaning* (e.g., "use red for underperformance")
- Never describe icon appearance — just write "add relevant icons" if the style calls for it
- Keep layouts flat with no overlapping elements — every element needs its own region
- Avoid complex/layered backgrounds

For detailed formatting specs, read `references/formatting-guide.md`.
For slide design principles, read `references/design-principles.md`.
For full worked examples (Strict / Standard / Visually Rich), read `references/examples.md`.

---

## Pre-Flight Steps (Always Do These First)

### Step 1 — Find the Template

Search the workspace folder for any `.pptx` file that looks like a template (single-slide
files, files with "template" in the name, or files the user names directly).

- **Found:** Ask to confirm — *"I found [filename]. Should I use this as the Oria template?"*
- **Not found:** Ask the user to drop a one-slide branded `.pptx` into the folder or chat
- **User explicitly provided one:** Use it directly without asking

### Step 2 — Determine Visual Style

Ask:

> *"How visually rich should the presentation be?"*

| Option | What it means |
|--------|---------------|
| **A — Strict / Clean** | No icons, no illustrations. Professional, content-focused. Default for board decks, data reports |
| **B — Standard** | Icons on appropriate slides where they aid comprehension. No illustrations |
| **C — Visually Rich** | Icons + illustrations. If chosen, also ask: *"What illustration style do you prefer?"* (photorealism, corporate Memphis, isometric, hand-drawn, abstract geometric, minimalist line art) |

Record the choice and apply it consistently across all slides.

### Step 3 — Assess Content Input

Determine which mode applies:

- **Mode 1 — Content already split by slides:** headings, numbered slides, clear per-slide
  boundaries. Use structure as-is, write Oria instructions for each.
- **Mode 2 — Raw unsplit content:** a document, article, brief, bullet notes. Split into
  slides first (see below), then write instructions.

---

## Mode 2: Splitting Content into Slides

When content isn't already slide-by-slide:

1. Analyse the material — understand subject, key messages, narrative arc, logical sections
2. Determine slide count — one slide per major idea; respect any user-specified count
3. Propose structure — title slide, section dividers, content slides, closing slide; each
   gets a clear title and purpose
4. **Show the proposed structure and wait for user approval before building**

---

## What Each Slide Needs

Every slide must have **Page Description** and **Page Content**. **Page Charts** is optional
(only add it when there's a data chart on that slide).

See `references/formatting-guide.md` for the exact format of each block and worked examples.
See `references/design-principles.md` for how to write strong, consultant-quality slides.

---

## Build Process

Once all Oria instructions are ready:

1. **Write the instructions** to `work/instructions.json`, a list with one object per slide:
   ```json
   [{"title": "Slide title", "description": "Page Description text",
     "content": "Page Content text", "charts": "Page Charts spec, or leave this key out"}]
   ```

2. **Build the deck.** The script copies the first template slide once per instruction and fills the largest
   text placeholder with the full block, one paragraph per line:
   ```bash
   python3 scripts/build_instructions.py template.pptx work/instructions.json outputs/[Client]_Oria_Instructions_[Year].pptx --name "Presentation name"
   ```
   Each slide then holds:
   ```
   == [PRESENTATION NAME], SLIDE N — [Slide Title] ==

   === PAGE DESCRIPTION (ORIA LAYOUT) ===
   [Page Description text]

   === PAGE CONTENT ===
   [Page Content text]

   === PAGE CHARTS ===
   [Page Charts spec, left out when there is no chart]
   ```

3. **Check it:** `python3 scripts/office.py validate` and `python3 scripts/office.py text` on the output.

4. **Save** to the workspace as `[Client]_Oria_Instructions_[Year].pptx`

> **Needs:** `pip install python-pptx`.

---

## Output File Naming

```
[Client]_Oria_Instructions_[Year].pptx
```

Examples: `Acme_Oria_Instructions_2026.pptx`, `YourName_Oria_Q1_Decks_2026.pptx`

---

## Quick Checklist Before Building

- [ ] Template `.pptx` confirmed (one-slide branded file)
- [ ] Visual Style chosen (Strict / Standard / Visually Rich)
- [ ] If Visually Rich: illustration style noted
- [ ] Content input mode identified (Mode 1 or Mode 2)
- [ ] If Mode 2: slide structure proposed and approved by user
