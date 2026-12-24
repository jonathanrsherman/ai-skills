#!/usr/bin/env python3
"""Small Office helper used by several skills. Works in Claude Code, Codex and Antigravity.

  python scripts/office.py unpack   input.docx|input.pptx  folder/
  python scripts/office.py pack     folder/  output.docx|output.pptx
  python scripts/office.py validate output.docx|output.pptx
  python scripts/office.py text     output.docx|output.pptx
  python scripts/office.py pdf      output.docx|output.pptx  [out_folder]

unpack, pack, validate and text need only Python. pdf needs LibreOffice (soffice).
"""
import html
import os
import re
import shutil
import subprocess
import sys
import zipfile
import xml.dom.minidom as minidom


def unpack(src, folder):
    root = os.path.realpath(folder)
    os.makedirs(root, exist_ok=True)
    with zipfile.ZipFile(src) as z:
        for name in z.namelist():
            target = os.path.realpath(os.path.join(root, name))
            if target != root and not target.startswith(root + os.sep):
                sys.exit(f"Unsafe path in archive: {name}")
        z.extractall(root)
    print(f"Unpacked {src} to {folder}")


def pack(folder, out):
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    names = []
    for base, _, files in os.walk(folder):
        for f in files:
            full = os.path.join(base, f)
            names.append(os.path.relpath(full, folder).replace(os.sep, "/"))
    if "[Content_Types].xml" not in names:
        sys.exit("Not an unpacked Office file: [Content_Types].xml is missing")
    names.sort(key=lambda n: (n != "[Content_Types].xml", n))
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for n in names:
            z.write(os.path.join(folder, n), n)
    validate(out)


def validate(path):
    problems = []
    with zipfile.ZipFile(path) as z:
        names = set(z.namelist())
        if "[Content_Types].xml" not in names:
            problems.append("[Content_Types].xml is missing")
        for n in names:
            if n.endswith((".xml", ".rels")):
                try:
                    minidom.parseString(z.read(n))
                except Exception as e:
                    problems.append(f"{n}: {e}")
    if problems:
        sys.exit("Problems found:\n  " + "\n  ".join(problems))
    print(f"{path} is well formed")


def text(path):
    with zipfile.ZipFile(path) as z:
        parts = [n for n in z.namelist() if re.match(r"(word/document|ppt/slides/slide\d+)\.xml$", n)]
        parts.sort(key=lambda n: int(re.sub(r"\D", "", n) or 0))
        for n in parts:
            print(f"== {n}")
            for para in re.findall(r"<(?:a|w):p[ >].*?</(?:a|w):p>", z.read(n).decode("utf8"), re.S):
                line = "".join(re.findall(r"<(?:a|w):t(?: [^>]*)?>([^<]*)<", para))
                if line.strip():
                    print(html.unescape(line))


def pdf(path, out="."):
    exe = shutil.which("soffice") or shutil.which("libreoffice")
    mac = "/Applications/LibreOffice.app/Contents/MacOS/soffice"
    if not exe and os.path.exists(mac):
        exe = mac
    if not exe:
        sys.exit("LibreOffice is not installed. Deliver the Office file and say the PDF is missing.")
    os.makedirs(out, exist_ok=True)
    subprocess.run([exe, "--headless", "--convert-to", "pdf", "--outdir", out, path], check=True)


if __name__ == "__main__":
    commands = {"unpack": unpack, "pack": pack, "validate": validate, "text": text, "pdf": pdf}
    if len(sys.argv) < 3 or sys.argv[1] not in commands:
        sys.exit(__doc__)
    commands[sys.argv[1]](*sys.argv[2:])
