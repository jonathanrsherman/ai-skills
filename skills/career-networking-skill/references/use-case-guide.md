# Use Case Guide — Career Networking Skill

Extended examples and edge case handling per use case type.

---

## Job Search

**When to trigger:**
- "Who do I know at [company]?"
- "Find contacts for [role] roles"
- "Who can refer me to [company]?"
- "Help me prep for my application to [company]"

**Priority contacts:**
1. Alumni at target company (especially in hiring role)
2. Former colleagues now at target company
3. Second-degree connections via mutual strong ties
4. Recruiters or HR contacts at target company

**Output default:** Ranked shortlist + referral outreach draft

**Edge cases:**
- No warm contacts at target company → surface cold high-value contacts
  and suggest a LinkedIn connection request message instead
- Multiple target companies → run one search per company, stack results

---

## Networking (General Relationship Building)

**When to trigger:**
- "Who should I reconnect with?"
- "Find contacts in [industry]"
- "Who haven't I spoken to in a while?"
- "Build my outreach list for this week"

**Priority contacts:**
1. Contacts not reached in 90+ days (if last contact data available)
2. Connectors — people who bridge multiple networks
3. High-value titles in target sectors

**Output default:** Contact table + coffee chat outreach draft

**Edge cases:**
- No sector filter given → default to WEF, music, and tech contacts
- "Reconnect" language → sort by last contact date descending

---

## Sponsorship Outreach

**When to trigger:**
- "Find sponsors for [event/initiative]"
- "Who should I pitch for Return Records?"
- "Sponsorship contacts in [category]"
- "Find brand partners for The Ethereal"

**Priority contacts:**
1. Decision-makers with marketing/partnership budget authority
2. Brand managers at companies aligned with music/events/culture
3. Previous sponsors or warm brand contacts

**Output default:** Contact table (filtered by brand category) + sponsorship pitch draft

**Edge cases:**
- No specific event named → ask for event context before drafting pitch
- Large brand with multiple contacts → surface most senior relevant contact

---

## Artist Outreach (A&R / Booking / Collaboration)

**When to trigger:**
- "Find artists to reach out to"
- "Who should we book for [event]?"
- "A&R targets in [genre]"
- "Collaboration contacts"

**Priority contacts:**
1. Artists with existing warm relationship or prior collaboration
2. Managers or agents for target artists
3. Booking contacts at relevant venues

**Output default:** Contact table + booking/collab outreach draft

---

## General / Multi-Use

**When to trigger:**
- "Search my network for [keyword]"
- "Who do I know in [city/industry/company]?"
- No clear use case stated

**Behavior:**
- Run broad search across all dashboard categories
- Surface top 5 contacts across use cases
- Ask: "Are you targeting this for job search, sponsorship, or general networking?"
  before drafting outreach — use case matters for tone

---

## Output Format Decision Tree

```
User request received
        │
        ├─ Specific contact(s) named → Outreach draft only
        │
        ├─ Category/company named → Ranked shortlist + optional draft
        │
        ├─ Open-ended query → Contact table first, then ask about draft
        │
        └─ "Draft a message to [X]" → Skip search, go straight to draft
           using any dashboard context available for [X]
```
