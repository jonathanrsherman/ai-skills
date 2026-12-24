# Cover Letter Builder — Workflow Map

End-to-end flow from a pasted job description to a delivered DOCX + PDF cover letter.

```
┌─────────────────────────────────────────────────────────────────────────────┐
│  INPUT                                                                       │
│  Jonathan pastes a JD or shares a link / file                                │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  STAGE 1 — PARSE                                                             │
│  Extract from JD:                                                            │
│   ├─ Role title                                                              │
│   ├─ Company + parent entity                                                 │
│   ├─ Top 5–8 deliverables (verbs + objects)                                  │
│   ├─ Top 8–12 ATS keywords                                                   │
│   ├─ Mission / team mandate signal                                           │
│   ├─ Level signal (IC / lead / manager / director)                           │
│   ├─ Recipient inference (dept / hiring team)                                │
│   └─ Company HQ address (from JD, web, or ask)                               │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  STAGE 2 — MAP EVIDENCE                                                      │
│  Pull 2–3 strongest proof points from Jonathan's achievement library:        │
│   ├─ WEF (AI adoption, change mgmt, Davos, Salesforce migration, support)    │
│   ├─ Return Records (50+ albums, 3M streams, $300K events, 40+ partnerships) │
│   ├─ Deloitte ($800K AI platform, $50M fed program, music practice growth)   │
│   └─ SoundExchange (59M works migration)                                     │
│                                                                              │
│  Quick-check user before drafting unless user said "just go"                 │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  STAGE 3 — DRAFT BODY (250–300 words, 3 paragraphs)                          │
│   ¶1 Hook (60–80w):   Role + company + mission alignment + Jonathan's lane   │
│   ¶2 Proof (100–130w): Lead WEF metric + 1 supporting (Return Rec or DLT)    │
│   ¶3 Close (40–60w):   Unique combo + forward value + call to action         │
│                                                                              │
│  Voice: executive clarity, no em dashes, no hedging, no generic enthusiasm   │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  STAGE 4 — BUILD DOCX (node build_cover_letter.js)                           │
│   Format spec:                                                               │
│   ├─ US Letter, 720 DXA (0.5 in / 1.27 cm) narrow margins                    │
│   ├─ Garamond throughout                                                     │
│   ├─ Header name: small caps, 24pt bold, centered                            │
│   ├─ Header subline (contact): small caps, 12pt, centered                    │
│   ├─ Body: 11pt, 1.15 line spacing                                           │
│   ├─ Order: header → date → 4-line recipient → salutation → body → close    │
│   └─ Output: outputs/Jonathan_Sherman_Cover_Letter__X_.docx   │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  STAGE 5 — VALIDATE + PDF                                                    │
│   ├─ python3 scripts/office.py validate [docx]  ← fix XML errors             │
│   └─ python3 scripts/office.py pdf [docx] outputs/                           │
└─────────────────────────────────────────────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│  STAGE 6 — PRESENT                                                           │
│   the file delivery step([docx, pdf])  — DOCX first, then PDF                         │
│   Naming: Jonathan_Sherman_Cover_Letter__[Company]_.docx / .pdf              │
└─────────────────────────────────────────────────────────────────────────────┘
```

## Decision Branches

**Missing recipient address?**
→ Ask user, OR default to corporate HQ from public knowledge.

**Missing recipient name?**
→ Default salutation: `To Whom It May Concern,` (Spotify / J.P. Morgan style)

**Internal WEF role?**
→ Swap contact subline to WEF address + work email + work phone.

**Role under $175K floor or wrong fit?**
→ Surface concern before drafting and ask whether to proceed.

**JD too thin?**
→ Ask for the full posting URL or text before drafting.
