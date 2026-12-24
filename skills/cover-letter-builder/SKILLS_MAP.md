# Skills Map — How Cover Letter Builder Fits

This skill is one node in Jonathan's job-search skill stack. Each skill has a single, sharp
purpose; together they form a pipeline from JD intake to final application package.

```
                          ┌────────────────────────────┐
                          │  JOB DESCRIPTION (input)   │
                          └────────────────────────────┘
                                       │
                ┌──────────────────────┼──────────────────────┐
                ▼                      ▼                      ▼
       ┌────────────────┐    ┌──────────────────┐   ┌─────────────────────┐
       │ resume-        │    │ cover-letter-    │   │ career-networking-  │
       │ customizer     │    │ builder          │   │ skill               │
       │                │    │  (THIS SKILL)    │   │                     │
       │ Tailors resume │    │ Drafts + builds  │   │ Surfaces contacts   │
       │ to JD; DOCX +  │    │ exact-format     │   │ from Jonathan's     │
       │ PDF, Garamond  │    │ DOCX + PDF       │   │ network for warm    │
       │ 1-pg / 2-pg    │    │ cover letter     │   │ intros / referrals  │
       └────────────────┘    └──────────────────┘   └─────────────────────┘
                │                      │                      │
                └──────────────────────┼──────────────────────┘
                                       ▼
                          ┌────────────────────────────┐
                          │  APPLICATION PACKAGE       │
                          │  • Resume (DOCX + PDF)     │
                          │  • Cover Letter (DOCX+PDF) │
                          │  • Referral list           │
                          └────────────────────────────┘
                                       │
                                       ▼
                          ┌────────────────────────────┐
                          │ job-application-case-deck  │
                          │ (when interview cases are  │
                          │  required)                 │
                          └────────────────────────────┘
                                       │
                                       ▼
                          ┌────────────────────────────┐
                          │ personal-brand-deck        │
                          │ (for final-round / speaker │
                          │  / leadership conversations)│
                          └────────────────────────────┘
```

## Skill Boundaries

| Skill | Scope | Output |
|-------|-------|--------|
| **cover-letter-builder** (this) | Cover letter only. Reads JD, drafts body, formats DOCX + PDF. | DOCX + PDF in `outputs/` |
| resume-customizer | Resume only. JD-tailored bullets and summary. | DOCX + PDF (1-pg + 2-pg) |
| career-networking-skill | Contact search from 43K+ contact book. Outreach drafts. | Ranked contact list + draft messages |
| job-application-case-deck | Interview case presentation. | Branded PPTX |
| personal-brand-deck | Personal narrative for senior conversations / speaking. | Branded PPTX |
| return-records-letterhead | Return Records legal/letterhead docs (not job-search). | DOCX + PDF |

## When to Trigger Cover Letter Builder

Triggers (any of these from Jonathan):
- "Write a cover letter for [Company]"
- "Draft a cover letter"
- "Make me a cover letter for this role"
- "Apply for [role] with a cover letter"
- "Tailor a cover letter for"
- "Cover letter for the [role]"
- "Build a CL for"
- Pastes a JD with any of: "write CL", "draft this", "apply to this"

## When NOT to Trigger

- Pure resume-tailoring request → use `resume-customizer`
- Networking outreach drafts → use `career-networking-skill`
- Case study / interview deck → use `job-application-case-deck`
- General career advice without a JD → answer conversationally

## Co-Triggering Pattern

When Jonathan says "apply to this role" or "help me apply for [JD]", trigger **both**:
1. `resume-customizer` (resume DOCX + PDF)
2. `cover-letter-builder` (cover letter DOCX + PDF)

Then offer to run `career-networking-skill` for referral targets at the company.
