#!/usr/bin/env python3
"""Fill a branded template with Oria slide instructions, one slide per instruction.

  python scripts/build_instructions.py template.pptx instructions.json output.pptx --name "Deck name"
"""
import argparse
import copy
import json
import os

from pptx import Presentation


def block(name, n, s):
    lines = [f"== {name}, SLIDE {n} \u2014 {s['title']} ==", ""]
    lines += ["=== PAGE DESCRIPTION (ORIA LAYOUT) ===", *s["description"].split("\n"), ""]
    lines += ["=== PAGE CONTENT ===", *s["content"].split("\n")]
    if s.get("charts"):
        lines += ["", "=== PAGE CHARTS ===", *s["charts"].split("\n")]
    return "\n".join(lines)


def body(slide):
    boxes = [s for s in slide.shapes if s.has_text_frame]
    holders = [s for s in boxes if s.is_placeholder and s.placeholder_format.idx != 0]
    pick = holders or boxes
    if not pick:
        raise SystemExit("The first template slide has no text box to fill")
    return max(pick, key=lambda s: (s.width or 0) * (s.height or 0))


def duplicate(prs, src):
    new = prs.slides.add_slide(src.slide_layout)
    for shape in list(new.shapes):
        shape._element.getparent().remove(shape._element)
    ids = {}
    for rid, rel in src.part.rels.items():
        if rel.is_external:
            ids[rid] = new.part.relate_to(rel.target_ref, rel.reltype, is_external=True)
        elif not rel.reltype.endswith(("/slideLayout", "/notesSlide")):
            ids[rid] = new.part.relate_to(rel.target_part, rel.reltype)
    for shape in src.shapes:
        el = copy.deepcopy(shape._element)
        for node in el.iter():
            for key, value in list(node.attrib.items()):
                if "/relationships}" in key and value in ids:
                    node.set(key, ids[value])
        new.shapes._spTree.append(el)
    return new


def main():
    a = argparse.ArgumentParser()
    a.add_argument("template"); a.add_argument("instructions"); a.add_argument("output")
    a.add_argument("--name", required=True)
    a = a.parse_args()
    with open(a.instructions, encoding="utf8") as f:
        items = json.load(f)
    if not items:
        raise SystemExit("The instructions file is empty")
    prs = Presentation(a.template)
    if not len(prs.slides):
        raise SystemExit("The template has no slides")
    first = prs.slides[0]
    slides = [first] + [duplicate(prs, first) for _ in items[1:]]
    for n, (slide, s) in enumerate(zip(slides, items), 1):
        body(slide).text_frame.text = block(a.name, n, s)
    ids = prs.slides._sldIdLst
    for extra in list(ids)[1:len(ids) - len(items) + 1]:
        prs.part.drop_rel(extra.rId)
        ids.remove(extra)
    os.makedirs(os.path.dirname(os.path.abspath(a.output)), exist_ok=True)
    prs.save(a.output)
    print(f"Wrote {len(items)} slides to {a.output}")


if __name__ == "__main__":
    main()
