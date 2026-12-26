# ai-skills

The one source copy of Jonathan's agent skills, shared by Claude Code, Codex and Antigravity.

## Layout
- `skills/<name>/SKILL.md`: Jonathan's own skills. This folder is what the plugin installs.
- `vendor/<name>/SKILL.md`: general skills made by other people. Kept for reference and not installed by default.
- `playbooks/`: written procedures that are not skills.
- `brand-kits/brand-kits.md`: fonts, colors, themes, formats, symbols, shapes and objects for each brand kit. Read it before making anything in one of those looks.
- `.claude-plugin/`: the plugin files that Claude Code reads.

## Writing style
- No quotation marks and no em dashes in anything Jonathan reads. Jonathan uses voice notes and finds them distracting.
- Executive style, low density. Lead with the answer.
- Draft outreach for Jonathan to review. Never send it.

## Rules for changing a skill
- Work on a branch and open a pull request. Do not push to main.
- Keep `name` the same as the folder and the description under 1,024 characters.
- Use paths relative to the skill folder, plus `inputs/`, `work/` and `outputs/` in the workspace. Do not use paths that exist in one tool only.
- Name what to do, not one tool's command. For example, say deliver the files, not the name of a delivery command.
- `scripts/office.py` is copied into each skill that needs it so that every skill works alone. Change all copies together.

## Never commit
- Passwords, keys, tokens or client secret files.
- Contact books, email exports or anything with other people's details.
- Material from a former employer that is covered by a confidentiality agreement.
