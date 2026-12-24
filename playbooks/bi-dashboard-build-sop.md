# BI Dashboard Build: Standard Operating Procedure

Source: Claude chat BI dashboard build workflow, Dashboard Builder project, May 21, 2026.

**Step 1 — Requirements (Voice)**
Use Claude or ChatGPT Voice to dictate business requirements. Cover: purpose, audience, key questions the dashboard must answer, and desired outcomes.

**Step 2 — KPIs & Data Gaps**
From the requirements transcript, extract key metrics and KPIs. Flag any missing data sources and document what needs to be collected or approximated.

**Step 3 — Data Compilation**
Gather all relevant `.xlsx` and `.csv` files. Prompt Claude or ChatGPT to compile them into a unified `.csv` with standardized fields: `name`, `location`, `timeframe`, `company`, `metric`, `value`.

**Step 4 — Technical Documentation**
Use Claude or ChatGPT Voice to draft a `.docx` covering: business requirements, technical requirements, data sources, KPI definitions, and dashboard scope.

**Step 5 — JSON Spec**
Prompt Claude or ChatGPT to generate a `.json` file encoding: dashboard title, KPIs, chart types, data bindings, filters, and theme preferences, based on the doc from Step 4.

**Step 6 — Dashboard Build (Claude Code)**
Feed the `.json` spec and `.csv` data into Claude Code. Specify theme, style, tone, and layout direction. Output: a production-ready HTML BI dashboard.
