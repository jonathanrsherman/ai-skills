# AI Skills

One source copy of Jonathan's agent skills in the shared SKILL.md format.

## Use them

**Claude Code**
```
/plugin marketplace add jonathanrsherman/ai-skills
/plugin install jonathan-skills@jonathan-ai-skills
```

**Codex and Antigravity:** both read skills from `.agents/skills` in the project you open. Copy or link this library into a project once:
```
mkdir -p .agents && ln -s /path/to/ai-skills/skills .agents/skills
```

**Claude, ChatGPT and Gemini chat apps:** some plans can import this repo as a plugin. Where yours cannot, upload a skill folder as a zip and upload it again after a change.

## Jonathan's skills

- `adobe-presentation-creator`: Build presentations in the exact Adobe Summit Investor-Meeting visual language
- `ar-copilot`: Draft Return Records music-industry correspondence and A&R feedback, especially paid Groover curator submissions, artist follow-ups, songwriter ...
- `artist-press-kit`: Convert any text, bio, or narrative about a recording artist into a professionally formatted PPTX press kit using the Return Records dark-theme ...
- `board-seat-copilot`: Evaluate and communicate with founders, investors, potential cofounders, board members, advisors, and strategic partners on behalf of Jonathan ...
- `career-advice`: Help Jonathan Sherman make difficult career and work-life decisions
- `career-networking-skill`: Search and activate Jonathan Sherman's Career Networking Dashboard to surface relevant contacts, generate ranked shortlists, and draft ...
- `cover-letter-builder`: Build a customized, exactly-formatted DOCX + PDF cover letter for Jonathan Sherman from any job description
- `daily-job-scout`: Run Jonathan Sherman's daily job scout across every major, startup, remote, AI and ATS job board, score each match against his resume, and publish ...
- `dating-advice`: Provide personalized dating and relationship coaching and ready-to-send messages for Jonathan
- `financial-planner`: Analyze Jonathan Sherman's personal and business finances using current connected financial data or uploaded statements
- `girl-talk`: Draft and refine natural, confident, playful, direct and respectful text messages for Jonathan in dating, flirting, relationships and social ...
- `humanizer`: Rewrite text that sounds AI-generated while keeping the writer's facts, meaning, and voice
- `job-application-case-deck`: Build polished, company-branded interview case study decks from a single prompt
- `job-apps-finder`: Query and analyze Jonathan Sherman's Job Applications Dashboard (Job Search Tracker) to surface analytics, trends, skill aggregations, status ...
- `job-opportunity-customizer`: Customize Jonathan Sherman's Cover Letter and 1-Page and 2-Page Resumes for any job opportunity using his original DOCX templates
- `job-search-pipeline`: Run Jonathan Sherman's end-to-end job search pipeline: find and score roles, log them to the Job Search Pipeline Google Sheet, tailor resume and ...
- `nyc-footy`: Advise Jonathan Sherman on soccer, recreational leagues, NYC Footy (The Footy League), refereeing, officiating decisions, coaching, training, ...
- `oria-deck-builder`: Build Oria-ready PowerPoint instruction decks from any content source
- `personal-brand-deck`: Build a polished personal brand deck for Jonathan Sherman
- `resume-customizer`: Customize Jonathan Sherman's resume to match any job description, producing both DOCX and PDF versions with exact formatting
- `return-records-deck-builder`: Build polished Return Records business case PPTX decks from any business idea, problem, or opportunity
- `return-records-letterhead`: Format any document, letter, or content into official Return Records letterhead
- `toastmasters`: Prepare personalized Toastmasters meeting content for Jonathan Sherman, an experienced speaker and club leader

## Vendor skills

Made by other people, kept in `vendor/` and not installed by default. Move one into `skills/` to use it.

- `algorithmic-art`: Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration
- `benepass-reimbursement`: Submit expense reimbursements through Benepass (app.getbenepass.com)
- `brand-guidelines`: Applies Anthropic's official brand colors and typography to any sort of artifact that may benefit from having Anthropic's look-and-feel
- `call-to-book`: Make a phone call to book an appointment or reservation
- `cancel-unsubscribe`: Cancel a subscription or unsubscribe from a service
- `canvas-design`: Create beautiful visual art in .png and .pdf documents using design philosophy
- `event-planning`: Help plan an event
- `file-expenses`: Help submit an expense or reimbursement on any platform
- `file-form`: Handle small bureaucratic tasks
- `financial-calculator`: Run financial calculations and scenario comparisons
- `frontend-design`: Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one
- `grocery-shopping`: Help order groceries for delivery
- `hire-help`: Help find and book a service provider for a task
- `internal-comms`: A set of resources to help me write all kinds of internal communications, using the formats that my company likes to use
- `learn`: Use this skill when the user wants intellectual understanding
- `mcp-builder`: Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services through well-designed tools
- `meal-delivery`: Help order food timed to arrive at a specific time
- `paint`: Paint an original image in a watercolor style by writing code, not by calling an image model
- `prescription-refill`: Refill a prescription at a pharmacy
- `return-refund`: Help return an item or request a refund from any retailer
- `skill-creator`: Create new skills, modify and improve existing skills, and measure skill performance
- `slack-gif-creator`: Knowledge and utilities for creating animated GIFs optimized for Slack
- `theme-factory`: Toolkit for styling artifacts with a theme
- `web-artifacts-builder`: Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies (React, Tailwind CSS, ...

## Brand kits

[Brand kits](brand-kits/brand-kits.md): fonts, colors, themes, formats, symbols, shapes and objects for each brand, read from Jonathan's Figma files.

## Known gaps

- `adobe-presentation-creator` still needs its ribbon and logo images. It runs without them on plain backgrounds.
- `job-apps-finder`, `resume-customizer` and `personal-brand-deck` need Jonathan's own files in `inputs/`. They hold personal data, so they are not stored here.
