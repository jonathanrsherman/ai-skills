---
name: artist-press-kit
description: >
  Convert any text, bio, or narrative about a recording artist into a professionally
  formatted PPTX press kit using the Return Records dark-theme template. Use this skill
  whenever a user wants to build or generate an artist press kit, EPK (Electronic Press
  Kit), artist one-sheet, or performance showcase deck. Trigger on phrases like "build a
  press kit for [artist]", "create an EPK", "make an artist deck", "turn this bio into
  slides", "artist presentation", "showcase their music and background", or any request
  to convert artist information into a formatted presentation. Always use this skill when
  an artist's performance history, music catalog, stats, testimonials, or booking info
  needs to be formatted into a slide deck — even if the user doesn't say "press kit"
  explicitly.
---

> **Works in every tool.** Paths are relative to this skill folder or to the current workspace.
> `inputs/` holds files Jonathan supplies, `work/` holds scratch files and `outputs/` holds finished files.
> Create them if they are missing. If an input file is not there, ask Jonathan for it rather than inventing its contents.

# Artist Press Kit Skill

Converts any artist narrative, bio, or data into a polished PPTX press kit using the
Return Records dark-themed template (dark navy/black backgrounds, teal/cyan accents,
cinematic performer imagery).

---

## Template Location

```
assets/press-kit-template.pptx
```

Copy this to your working directory before editing:
```bash
cp assets/press-kit-template.pptx work/output-press-kit.pptx
```

---

## Slide Structure (14 Slides)

Map incoming artist content to these slides in order:

| # | Slide Purpose | Content to Insert |
|---|--------------|-------------------|
| 1 | **Hero / Cover** | Full-bleed artist photo (no text needed — image only) |
| 2 | **Artist Bio** | TITLE = Artist name (all caps). Body = 2-3 paragraph bio. Footer = Artist name |
| 3 | **Photo Grid A** | 3×3 grid of artist/performance photos + section label |
| 4 | **Photo Grid B** | 3×3 grid of additional photos + section label |
| 5 | **Stats / Reach** | 6× metric blocks: `[Number]+` stat + 1-line description each. Footer note = time range. Title = artist name |
| 6 | **Bio + Bullets A** | Artist photo right half, title + body paragraph + 3 bullet highlights left |
| 7 | **Bio + Bullets B** | Full-width text: title + body paragraph + 4 bullet points. Artist photo bottom-right |
| 8 | **Photo Grid C (4×4)** | 4-column, 4-row photo grid + title + footer label |
| 9 | **Photo Grid D (4×4)** | Same layout as slide 8, different photo set |
| 10 | **Features / Credits** | 4 column cards: each = section header + paragraph. Title at top. Footer = artist name |
| 11 | **Testimonials** | Intro sentence + 6 quoted testimonials with attribution. Title. Footer = artist name |
| 12 | **Services / Offerings** | 4 service/offering cards: each = TITLE + paragraph description. Footer label + artist image |
| 13 | **Closing Bio + Bullets** | Artist photo left half, title + body paragraph + 3-4 bullet points right |
| 14 | **Contact / CTA** | Full-bleed artist photo. Overlay: Artist Name (large), tagline, Email, Phone |

---

## Content Extraction Rules

When given raw artist text, extract into these categories before populating slides:

- **Name** → Used as title on slides 2, 5, 11, 14
- **Bio paragraphs** → Slides 2, 6, 7, 13
- **Key stats** (streams, followers, shows, cities, years active, etc.) → Slide 5
- **Bullet highlights** (genre, style, notable venues, collaborations, accolades) → Slides 6, 7, 13
- **Featured credits / press** (songs, albums, labels, publications) → Slide 10
- **Testimonials / client quotes** → Slide 11
- **Services / offerings** (DJ sets, live performance, songwriting, production, etc.) → Slide 12
- **Contact info** (email, phone, social handles) → Slide 14

If any category is missing, use placeholder text in the template style: `[INSERT: ...]`

---

## Editing Workflow

Follow the standard PPTX editing skill workflow:

1. **Unpack** the template PPTX:
   ```bash
   python3 scripts/office.py unpack work/output-press-kit.pptx work/unpacked/
   ```

2. **Edit slide XML files** in `work/unpacked/ppt/slides/` — replace Lorem Ipsum placeholders
   with real content. Match font sizes and text run structure from existing XML.

3. **Key XML replacement targets per slide:**
   - Text runs containing `Lorem ipsum` or `LOREM IPSUM` → replace with real content
   - Text runs containing `0K+` (stats slide) → replace with formatted number (e.g., `500K+`)
   - Text runs containing `mail@mailservices.com` → replace with real email
   - Text runs containing `(123) 456-7890` → replace with real phone number
   - Text runs containing `Russell` (testimonials slide) → replace with artist name

4. **Repack**:
   ```bash
   python3 scripts/office.py pack work/unpacked/ work/output-press-kit.pptx
   ```

5. **QA** — convert to images and visually inspect:
   ```bash
   python3 scripts/office.py pdf work/output-press-kit.pptx work/
   pdftoppm -jpeg -r 150 work/output-press-kit.pdf work/slide
   ```

---

## Design Rules (Preserve These)

- **Color palette**: Dark navy/black backgrounds (`0A0E1A`, `0D1117`), teal/cyan accents (`00E5FF`, `00BCD4`), white text
- **Typography**: White bold caps for section titles, regular white for body text
- **Photo placeholders**: Keep all image placeholder shapes — do not remove or resize
- **Footer labels**: Each slide has a small artist name label in lower-left or lower-right — always populate
- **Stats format**: Numbers use `+` suffix (e.g., `500K+`, `200+`). Description = 1 short sentence

---

## Output

- Save final file to `outputs/[ArtistName]-press-kit.pptx`
- give the finished files to Jonathan
- Note which slides need artist photos inserted manually (image slots cannot be auto-filled without actual photo assets)

---

## Example Input → Output Mapping

**Input:**
> "DJ Mara has performed at 300+ events across 15 cities. She has 2M+ streams on Spotify,
> 80K Instagram followers, and has worked with brands like Red Bull and Hennessy.
> Contact: mara@djmara.com / (917) 555-0100"

**Slide 2 Bio title:** `DJ MARA`
**Slide 5 Stats:**
- `300+` / Events Performed
- `2M+` / Total Streams
- `80K+` / Instagram Followers
- `15+` / Cities Performed
- `2+` / Brand Partnerships
- `[INSERT: additional stat]`

**Slide 14 Contact:**
- Name: `DJ MARA`
- Email: `mara@djmara.com`
- Phone: `(917) 555-0100`
