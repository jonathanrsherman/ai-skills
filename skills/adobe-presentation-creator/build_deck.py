#!/usr/bin/env python3
"""
Adobe Summit Deck Builder
=========================
Generates a PPTX in the exact Adobe Summit Investor-Meeting visual language
(red #EB0F00, rainbow-ribbon motif, Arial type, dark callout cards) from a
single JSON spec. All text is NATIVE + EDITABLE PowerPoint text.

Usage:
    python build_deck.py spec.json output.pptx

See SKILL.md for the spec schema and the slide-type catalog.
"""
import sys, json, os
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

# ---------------------------------------------------------------- brand tokens
ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")

RED        = RGBColor(0xEB, 0x0F, 0x00)   # signature Adobe red
RED_DARK   = RGBColor(0xB3, 0x0A, 0x00)
WHITE      = RGBColor(0xFF, 0xFF, 0xFF)
BLACK      = RGBColor(0x00, 0x00, 0x00)
NEAR_BLACK = RGBColor(0x11, 0x11, 0x11)
GRAY_LINE  = RGBColor(0xD9, 0xD9, 0xD9)
GRAY_TXT   = RGBColor(0x7E, 0x7E, 0x7E)
GRAY_DK    = RGBColor(0x40, 0x40, 0x40)
LIGHT_BG   = RGBColor(0xF1, 0xF1, 0xF1)
BLUE       = RGBColor(0x08, 0x54, 0xAD)   # accent blue (routes-to-market etc.)
CORAL      = RGBColor(0xFF, 0x64, 0x5A)   # ribbon coral/red-orange
GOLD       = RGBColor(0xFA, 0xAD, 0x00)   # ribbon gold
MAGENTA    = RGBColor(0xBC, 0x0D, 0x73)   # gradient magenta

HEAD_FONT = "Arial"
BODY_FONT = "Arial"
FINE_FONT = "Times New Roman"

EMU = 914400
SW, SH = int(13.333333 * EMU), int(7.5 * EMU)   # 16:9

# ----------------------------------------------------------------- helpers
def _set_fill(shape, color):
    shape.fill.solid(); shape.fill.fore_color.rgb = color
    shape.line.fill.background()

def _no_fill(shape):
    shape.fill.background(); shape.line.fill.background()

def _bg(slide, color):
    """Solid background rectangle covering whole slide (sent to back)."""
    r = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SW, SH)
    _set_fill(r, color)
    r.shadow.inherit = False
    _kill_shadow(r)
    _send_back(slide, r)
    return r

def _send_back(slide, shape):
    sp = shape._element
    sp.getparent().remove(sp)
    slide.shapes._spTree.insert(2, sp)

def _img_fullbleed(slide, path):
    if not os.path.exists(path):
        return  # brand image not supplied, keep the plain background
    slide.shapes.add_picture(path, 0, 0, SW, SH)

def _logo(slide, dark_on_light=False):
    """Adobe wordmark, bottom-left footer."""
    p = os.path.join(ASSETS, "adobe_logo.png")
    if not os.path.exists(p):
        return None
    w = int(0.85 * EMU); h = int(w * 191 / 791)
    pic = slide.shapes.add_picture(p, int(0.42 * EMU), SH - h - int(0.32 * EMU), w, h)
    return pic

def _txt(slide, x, y, w, h, runs, *, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
         wrap=True, space_after=None, line_spc=None):
    """
    Add a text box. `runs` = list of paragraphs; each paragraph is a list of
    (text, dict-of-style) run tuples. Style keys: size,bold,italic,color,font.
    """
    tb = slide.shapes.add_textbox(x, y, w, h); tf = tb.text_frame
    tf.word_wrap = wrap
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    for i, para in enumerate(runs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if space_after is not None: p.space_after = Pt(space_after)
        if line_spc is not None: p.line_spacing = line_spc
        for text, st in para:
            r = p.add_run(); r.text = text
            f = r.font
            f.name = st.get("font", BODY_FONT)
            f.size = Pt(st.get("size", 16))
            f.bold = st.get("bold", False)
            f.italic = st.get("italic", False)
            f.color.rgb = st.get("color", BLACK)
    return tb

def _kill_shadow(shape):
    """Explicitly remove any inherited/default outer shadow (Adobe cards are flat)."""
    spPr = shape._element.spPr
    # remove existing effect lists
    for tag in ('a:effectLst', 'a:effectDag'):
        for el in spPr.findall(qn(tag)):
            spPr.remove(el)
    # append an empty <a:effectLst/> to override theme-level shadow
    spPr.append(spPr.makeelement(qn('a:effectLst'), {}))
    # neutralize the style-level effectRef (idx 2 = theme shadow); set to idx 0
    style = shape._element.find(qn('p:style'))
    if style is not None:
        eff = style.find(qn('a:effectRef'))
        if eff is not None:
            eff.set('idx', '0')

def _card(slide, x, y, w, h, color, radius=0.10):
    shp = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE, x, y, w, h)
    _set_fill(shp, color); shp.shadow.inherit = False
    _kill_shadow(shp)
    if radius:
        try: shp.adjustments[0] = radius
        except Exception: pass
    return shp

def S(v): return int(v * EMU)

# ----------------------------------------------------------------- slide types
def slide_title(prs, s):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    _bg(sl, RED)
    _img_fullbleed(sl, os.path.join(ASSETS, "title_ribbon.png"))
    _txt(sl, S(0.6), S(0.55), S(6.5), S(0.6),
         [[("Adobe Summit", {"size": 24, "bold": True, "color": WHITE, "font": HEAD_FONT})]])
    _txt(sl, S(0.6), S(2.15), S(8.6), S(1.5),
         [[(s["title"], {"size": 60, "bold": True, "color": WHITE, "font": HEAD_FONT})]],
         line_spc=0.95)
    if s.get("subtitle"):
        _txt(sl, S(0.62), S(3.45), S(8.0), S(0.6),
             [[(s["subtitle"], {"size": 26, "color": WHITE, "font": HEAD_FONT})]])
    if s.get("date"):
        _txt(sl, S(0.62), S(4.45), S(6.0), S(0.5),
             [[(s["date"], {"size": 16, "color": WHITE, "font": HEAD_FONT})]])
    return sl

def slide_section(prs, s):
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    _bg(sl, RED)
    _img_fullbleed(sl, os.path.join(ASSETS, "section_ribbon.png"))
    _txt(sl, S(0.6), S(2.55), S(7.5), S(1.4),
         [[(s["title"], {"size": 44, "bold": True, "color": WHITE, "font": HEAD_FONT})]],
         line_spc=0.95)
    yy = 3.95
    if s.get("name"):
        _txt(sl, S(0.62), S(yy), S(7.0), S(0.5),
             [[(s["name"], {"size": 18, "color": WHITE, "font": HEAD_FONT})]]); yy += 0.5
    if s.get("subtitle"):
        _txt(sl, S(0.62), S(yy), S(7.0), S(0.5),
             [[(s["subtitle"], {"size": 18, "color": WHITE, "font": HEAD_FONT})]])
    _logo(sl)
    return sl

def _content_header(sl, title, eyebrow=None):
    if eyebrow:
        _txt(sl, S(0.6), S(0.32), S(11.5), S(0.4),
             [[(eyebrow, {"size": 11, "bold": True, "color": RED, "font": HEAD_FONT})]])
    _txt(sl, S(0.6), S(0.55), S(12.1), S(0.9),
         [[(title, {"size": 24, "bold": True, "color": BLACK, "font": HEAD_FONT})]],
         line_spc=0.95)

def slide_content(prs, s):
    """Title + bullet list (light bg)."""
    sl = prs.slides.add_slide(prs.slide_layouts[6])
    _bg(sl, WHITE)
    _content_header(sl, s["title"], s.get("eyebrow"))
    paras = []
    for b in s.get("bullets", []):
        if isinstance(b, dict):
            paras.append([(b.get("label", "") + "  ", {"size": 16, "bold": True, "color": BLACK}),
                          (b.get("text", ""), {"size": 16, "color": GRAY_DK})])
        else:
            paras.append([(b, {"size": 16, "color": BLACK})])
    tb = _txt(sl, S(0.62), S(1.75), S(11.9), S(5.0), paras, space_after=10, line_spc=1.05)
    # native bullets
    for p in tb.text_frame.paragraphs:
        _bullet(p, RED)
    _logo(sl)
    return sl

def _bullet(paragraph, color):
    pPr = paragraph._pPr
    if pPr is None:
        pPr = paragraph._p.get_or_add_pPr()
    buClr = pPr.makeelement(qn('a:buClr'), {}); srgb = pPr.makeelement(qn('a:srgbClr'), {'val': '%02X%02X%02X' % (color[0], color[1], color[2])})
    buClr.append(srgb)
    buFont = pPr.makeelement(qn('a:buFont'), {'typeface': 'Arial'})
    buChar = pPr.makeelement(qn('a:buChar'), {'char': '\u2022'})
    for el in (buClr, buFont, buChar): pPr.append(el)
    paragraph.level = 0
    pPr.set('marL', '228600'); pPr.set('indent', '-228600')

def slide_two_col(prs, s):
    """Two columns of bullets under a shared title."""
    sl = prs.slides.add_slide(prs.slide_layouts[6]); _bg(sl, WHITE)
    _content_header(sl, s["title"], s.get("eyebrow"))
    cols = s["columns"][:2]
    xs = [S(0.62), S(6.9)]; cw = S(5.7)
    for ci, col in enumerate(cols):
        _txt(sl, xs[ci], S(1.75), cw, S(0.5),
             [[(col["heading"], {"size": 18, "bold": True, "color": RED, "font": HEAD_FONT})]])
        paras = [[(b, {"size": 15, "color": BLACK})] for b in col.get("bullets", [])]
        tb = _txt(sl, xs[ci], S(2.35), cw, S(4.3), paras, space_after=8, line_spc=1.05)
        for p in tb.text_frame.paragraphs: _bullet(p, RED)
    _logo(sl)
    return sl

def slide_three_pillar(prs, s):
    """Three audience/strategy pillars — gradient header cards + body."""
    sl = prs.slides.add_slide(prs.slide_layouts[6]); _bg(sl, WHITE)
    _content_header(sl, s["title"], s.get("eyebrow"))
    cols = s["pillars"][:3]
    grad = [RED, MAGENTA, BLUE]
    gap = S(0.3); x0 = S(0.62); cw = (SW - 2 * x0 - 2 * gap) // 3
    top = S(1.9)
    for i, col in enumerate(cols):
        x = x0 + i * (cw + gap)
        hd = _card(sl, x, top, cw, S(0.95), grad[i % 3], radius=0.06)
        tf = hd.text_frame; tf.word_wrap = True
        tf.margin_left = tf.margin_right = S(0.12)
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = col["heading"]
        r.font.name = HEAD_FONT; r.font.size = Pt(15); r.font.bold = True; r.font.color.rgb = WHITE
        paras = [[(b, {"size": 13, "color": BLACK})] for b in col.get("bullets", [])]
        tb = _txt(sl, x + S(0.05), top + S(1.15), cw - S(0.1), S(3.8), paras, space_after=7, line_spc=1.03)
        for p in tb.text_frame.paragraphs: _bullet(p, grad[i % 3])
    _logo(sl)
    return sl

def slide_stats(prs, s):
    """Big number callouts on dark cards."""
    sl = prs.slides.add_slide(prs.slide_layouts[6]); _bg(sl, WHITE)
    _content_header(sl, s["title"], s.get("eyebrow"))
    stats = s["stats"][:4]
    n = len(stats); gap = S(0.3); x0 = S(0.62)
    cw = (SW - 2 * x0 - (n - 1) * gap) // n
    top = S(2.2); ch = S(3.0)
    for i, st in enumerate(stats):
        x = x0 + i * (cw + gap)
        card = _card(sl, x, top, cw, ch, NEAR_BLACK, radius=0.05)
        _txt(sl, x + S(0.1), top + S(0.55), cw - S(0.2), S(1.2),
             [[(st["value"], {"size": 48, "bold": True, "color": WHITE, "font": HEAD_FONT})]],
             align=PP_ALIGN.CENTER)
        _txt(sl, x + S(0.15), top + S(1.85), cw - S(0.3), S(1.0),
             [[(st["label"], {"size": 14, "color": GRAY_LINE})]],
             align=PP_ALIGN.CENTER)
    if s.get("footnote"):
        _txt(sl, S(1.6), SH - S(0.46), S(11.0), S(0.3),
             [[(s["footnote"], {"size": 8, "color": GRAY_TXT, "font": FINE_FONT})]])
    _logo(sl)
    return sl

def slide_table(prs, s):
    """Financial / data table — Adobe style (header row, thin gray rules)."""
    sl = prs.slides.add_slide(prs.slide_layouts[6]); _bg(sl, WHITE)
    _content_header(sl, s["title"], s.get("eyebrow"))
    rows = s["rows"]; headers = s.get("headers")
    ncol = len(rows[0])
    nrow = len(rows) + (1 if headers else 0)
    x, y = S(0.62), S(1.9); w = SW - 2 * S(0.62); h = S(0.55) * nrow
    if h > S(4.8): h = S(4.8)
    gtbl = sl.shapes.add_table(nrow, ncol, x, y, w, h).table
    # kill default banding/style by clearing first-row & banding flags
    tblPr = gtbl._tbl.tblPr
    tblPr.set('firstRow', '0'); tblPr.set('bandRow', '0')
    r0 = 0
    if headers:
        for c, htxt in enumerate(headers):
            cell = gtbl.cell(0, c); cell.fill.solid(); cell.fill.fore_color.rgb = WHITE
            _cell_text(cell, htxt, size=12, bold=True, color=BLACK,
                       align=PP_ALIGN.LEFT if c == 0 else PP_ALIGN.RIGHT)
        r0 = 1
    for ri, row in enumerate(rows):
        for c, val in enumerate(row):
            cell = gtbl.cell(ri + r0, c); cell.fill.solid(); cell.fill.fore_color.rgb = WHITE
            _cell_text(cell, str(val), size=12,
                       bold=(c == 0), color=BLACK if c == 0 else GRAY_DK,
                       align=PP_ALIGN.LEFT if c == 0 else PP_ALIGN.RIGHT)
    if s.get("footnote"):
        _txt(sl, S(1.6), SH - S(0.46), S(11.0), S(0.35),
             [[(s["footnote"], {"size": 8, "color": GRAY_TXT, "font": FINE_FONT})]])
    _logo(sl)
    return sl

def _cell_text(cell, text, *, size, bold, color, align):
    cell.vertical_anchor = MSO_ANCHOR.MIDDLE
    cell.margin_left = cell.margin_right = S(0.1)
    cell.margin_top = cell.margin_bottom = S(0.03)
    tf = cell.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.alignment = align
    r = p.add_run(); r.text = text
    r.font.name = BODY_FONT; r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color

def slide_callout(prs, s):
    """Big statement on a dark band with optional supporting bullets."""
    sl = prs.slides.add_slide(prs.slide_layouts[6]); _bg(sl, WHITE)
    _content_header(sl, s["title"], s.get("eyebrow"))
    card = _card(sl, S(0.62), S(1.95), SW - 2 * S(0.62), S(4.4), NEAR_BLACK, radius=0.03)
    _txt(sl, S(1.1), S(2.5), SW - 2 * S(1.1), S(1.6),
         [[(s["statement"], {"size": 34, "bold": True, "color": WHITE, "font": HEAD_FONT})]],
         line_spc=1.0)
    if s.get("bullets"):
        paras = [[(b, {"size": 16, "color": GRAY_LINE})] for b in s["bullets"]]
        tb = _txt(sl, S(1.12), S(4.2), SW - 2 * S(1.12), S(2.0), paras, space_after=8, line_spc=1.05)
        for p in tb.text_frame.paragraphs: _bullet(p, CORAL)
    _logo(sl)
    return sl

def slide_closing(prs, s):
    """Final red slide with centered Adobe logo (endcard)."""
    sl = prs.slides.add_slide(prs.slide_layouts[6]); _bg(sl, RED)
    p = os.path.join(ASSETS, "adobe_logo.png")
    w = S(2.6); h = int(w * 191 / 791)
    if os.path.exists(p):
        sl.shapes.add_picture(p, (SW - w) // 2, (SH - h) // 2, w, h)
    if s.get("title"):
        _txt(sl, S(1.0), (SH // 2) + h, S(11.3), S(0.8),
             [[(s["title"], {"size": 20, "color": WHITE, "font": HEAD_FONT})]],
             align=PP_ALIGN.CENTER)
    return sl

DISPATCH = {
    "title": slide_title, "section": slide_section, "content": slide_content,
    "two_col": slide_two_col, "three_pillar": slide_three_pillar,
    "stats": slide_stats, "table": slide_table, "callout": slide_callout,
    "closing": slide_closing,
}

def build(spec, out):
    prs = Presentation()
    prs.slide_width = SW; prs.slide_height = SH
    for s in spec["slides"]:
        t = s.get("type", "content")
        DISPATCH.get(t, slide_content)(prs, s)
    prs.save(out)
    print(f"Saved {out} ({len(spec['slides'])} slides)")

if __name__ == "__main__":
    spec = json.load(open(sys.argv[1]))
    build(spec, sys.argv[2] if len(sys.argv) > 2 else "deck.pptx")
