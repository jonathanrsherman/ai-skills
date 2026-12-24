#!/usr/bin/env node
/**
 * build_cover_letter.js
 *
 * Builds Jonathan Sherman's cover letter DOCX with the exact format:
 *   - US Letter, 720 DXA (0.5 in / 1.27 cm) narrow margins
 *   - Garamond throughout
 *   - Header: name in small caps 24pt bold centered; contact subline small caps 12pt centered
 *   - Body: 11pt, 1.15 line spacing
 *   - Order: header, date, recipient block (4 lines), salutation, body paragraphs, Sincerely, Jonathan Sherman
 *
 * Usage:
 *   node build_cover_letter.js --config /path/to/config.json
 *
 * Or pass the inputs as flags (see arg parser below).
 */

const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, AlignmentType
} = require("docx");

// ---------- arg parsing ----------
function parseArgs(argv) {
  const args = {};
  for (let i = 2; i < argv.length; i++) {
    const k = argv[i];
    if (k.startsWith("--")) {
      args[k.slice(2)] = argv[i + 1];
      i++;
    }
  }
  return args;
}
const args = parseArgs(process.argv);

let cfg;
if (args.config) {
  cfg = JSON.parse(fs.readFileSync(args.config, "utf8"));
} else {
  cfg = {
    name: args.name || "Jonathan Russell Sherman",
    contact: args.contact ||
      "New York, NY 10013 ● (301) 335-2794 ● jonathan.r.sherman@gmail.com ● linkedin.com/in/jrsherman18",
    date: args.date,
    company: args.company,
    attn: args.attn,
    street: args.street,
    citystate: args.citystate,
    salutation: args.salutation || "To Whom It May Concern",
    bodyFile: args.bodyfile,
    out: args.out,
    signature: args.signature || "Jonathan Sherman",
  };
}

// validate
const required = ["date", "company", "attn", "street", "citystate", "bodyFile", "out"];
for (const k of required) {
  if (!cfg[k]) {
    console.error(`Missing required input: ${k}`);
    process.exit(1);
  }
}

const bodyText = fs.readFileSync(cfg.bodyFile, "utf8").trim();
// split body on blank lines into paragraphs
const bodyParagraphs = bodyText
  .split(/\n\s*\n/)
  .map(p => p.replace(/\s+/g, " ").trim())
  .filter(Boolean);

// ---------- helpers ----------
const GARAMOND = "Garamond";
const BODY_SIZE = 22;     // 11pt
const NAME_SIZE = 48;     // 24pt
const SUB_SIZE = 24;      // 12pt
const LINE_115 = 276;     // 1.15 line spacing
const MARGIN = 720;       // 0.5 in / 1.27 cm narrow

// blank-line paragraph for vertical spacing
function blank() {
  return new Paragraph({
    spacing: { line: LINE_115, lineRule: "auto", after: 0 },
    children: [new TextRun({ text: "", font: GARAMOND, size: BODY_SIZE })],
  });
}

// body paragraph with 11pt Garamond 1.15 spacing
function body(text, opts = {}) {
  return new Paragraph({
    spacing: { line: LINE_115, lineRule: "auto", after: 0 },
    alignment: opts.alignment || AlignmentType.LEFT,
    children: [new TextRun({
      text,
      font: GARAMOND,
      size: BODY_SIZE,
      bold: !!opts.bold,
    })],
  });
}

// header name: small caps, 24pt, bold, centered
function headerName(text) {
  return new Paragraph({
    spacing: { line: LINE_115, lineRule: "auto", after: 0 },
    alignment: AlignmentType.CENTER,
    children: [new TextRun({
      text,
      font: GARAMOND,
      size: NAME_SIZE,
      bold: true,
      smallCaps: true,
    })],
  });
}

// header contact subline: small caps, 12pt, centered
function headerSub(text) {
  return new Paragraph({
    spacing: { line: LINE_115, lineRule: "auto", after: 0 },
    alignment: AlignmentType.CENTER,
    children: [new TextRun({
      text,
      font: GARAMOND,
      size: SUB_SIZE,
      smallCaps: true,
    })],
  });
}

// ---------- assemble document ----------
const children = [
  headerName(cfg.name),
  headerSub(cfg.contact),
  blank(),
  body(cfg.date),
  blank(),
  body(cfg.company),
  body(`Attn: ${cfg.attn}`),
  body(cfg.street),
  body(cfg.citystate),
  blank(),
  body(`${cfg.salutation},`),
  blank(),
];

for (const p of bodyParagraphs) {
  children.push(body(p));
  children.push(blank());
}

children.push(body("Sincerely,"));
children.push(blank());
children.push(body(cfg.signature));

const doc = new Document({
  styles: {
    default: {
      document: { run: { font: GARAMOND, size: BODY_SIZE } },
    },
  },
  sections: [{
    properties: {
      page: {
        size: { width: 12240, height: 15840 },
        margin: { top: MARGIN, right: MARGIN, bottom: MARGIN, left: MARGIN },
      },
    },
    children,
  }],
});

Packer.toBuffer(doc).then(buffer => {
  fs.mkdirSync(path.dirname(cfg.out), { recursive: true });
  fs.writeFileSync(cfg.out, buffer);
  console.log(`Wrote: ${cfg.out}`);
}).catch(err => {
  console.error("Build failed:", err);
  process.exit(1);
});
