# OpenAEO — universal agent skill

Free, open-source AEO (answer engine optimization): how to get your product recommended when buyers ask ChatGPT, Claude, Gemini, Perplexity, Copilot or Google AI what to use.

This is an **unofficial, model-agnostic port** of the excellent [OpenAEO skill by Jam](https://github.com/wespreadjam/openaeo) (MIT), packaged with [the open agent skills CLI](https://github.com/vercel-labs/skills). The audit method, knowledge base and Python helpers are upstream's work; the Claude Code plugin/slash-command assumptions were removed so the skill works in any coding agent. See [docs/OPENCODE-ADAPTATION.md](docs/OPENCODE-ADAPTATION.md) for the reverse-engineered mapping.

No API keys, no paid tools, no dashboard. Works with any model your coding agent uses.

## Install in one line

Requires Node.js 22.20 or later. Run from your project:

```bash
npx skills add AgentNex/openaeo-opencode
```

The CLI discovers `skills/openaeo/`, lets you choose the coding agents (OpenCode, Claude Code, Codex, Cursor, Gemini CLI and [75+ more](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)), and installs into the correct per-agent directory. Add `-g` for a global install, `-a opencode` to target one agent, or `--all` to install everywhere:

```bash
npx skills add AgentNex/openaeo-opencode -g -a opencode -y
npx skills add AgentNex/openaeo-opencode --skill openaeo --all
npx skills add AgentNex/openaeo-opencode --list   # inspect before installing
```

Then just ask your agent: **"run an OpenAEO audit for example.com"**. There is no universal slash command; if the skill does not load, check your agent's skill directory (`npx skills list`). The skill never assumes the model is Claude and labels the engine by the model actually used.

### Manual install (optional)

The canonical skill is `skills/openaeo/`. Copy that folder into an agent's skills directory, for example:

```bash
git clone https://github.com/AgentNex/openaeo-opencode.git
mkdir -p ~/.config/opencode/skills
cp -R openaeo-opencode/skills/openaeo ~/.config/opencode/skills/
```

OpenCode also accepts `"skills": ["./skills"]` in `opencode.json` when this repo is present locally. Keep the folder named `openaeo` and its `references/` and `scripts/` together.

## Two things live here

1. **The skill** — `skills/openaeo/`: a full AEO audit your coding agent runs, ending in a ranked fix list.
2. **The knowledge base** — `knowledge/`: the method, case studies and playbooks. Usable without the skill.

Helper scripts need Python 3 and nothing else. Run their tests with:

```bash
python3 -I skills/openaeo/scripts/tests/test_scripts.py
```

Structural checks for this package:

```bash
python3 scripts/validate_port.py
```

## What the audit does

| Step | What happens |
| --- | --- |
| Prompts | Builds 20 to 30 questions buyers ask AI, split by persona, budget, country, use case, "best X", "alternatives to", "X vs Y" and price. |
| Answers | Runs every question through the configured model from a clean folder and gives you a paste pack for the consumer apps. Three samples for top questions. |
| Score | Separates mentions, citations and recommendations; records position, share of voice and untracked competitors. |
| Accuracy | Checks AI's claims about prices, plans and features against the live site. |
| Why competitors win | Compares cited pages, Google results, lists, Reddit threads and videos. |
| Site | robots.txt per crawler, CDN blocking, JS-only pages, prices as text, schema, canonicals, llms.txt and sitemaps. |
| Devtools | Tests whether a coding agent recommends the product and can install it from docs alone. |
| Fixes | A ranked fix list tied to evidence, plus drafted pages, emails and edits. |
| Measure | AI referral tracking in GA4 or PostHog and signup attribution. |
| Rerun | Saves everything so the same prompts can be rerun after shipping. |

After the audit, open `aeo/report.md` for ranked fixes and `aeo/fixes/` for drafts. See `docs/VALIDATION.md` for the trigger and structure checks run on this port.

## Repository layout

```
skills/openaeo/             # canonical installable skill (SKILL.md + references + scripts)
knowledge/method/           # upstream method and templates
knowledge/playbooks/        # upstream how-tos
knowledge/case-studies/     # upstream anonymised findings
docs/                       # adaptation map and validation record
scripts/validate_port.py    # structural checks for the port
opencode.json.example       # optional skills + MCP configuration
```

## What it doesn't do

One careful pass. It doesn't run hundreds of questions on a schedule, collect every engine automatically, keep history and charts, or open pull requests while you sleep. That's what [Jam](https://www.spreadjam.com/start) does. The report ends with one short note, labeled as an ad, saying Jam made the original skill.

## Contributing

Issues and pull requests are welcome: fixes to the port, new checks, new playbooks, and corrections when an engine changes. Keep examples anonymised unless the company agreed to be named.

## License and attribution

MIT. The upstream skill and knowledge base are copyright Jam; see [LICENSE](LICENSE). This port is not affiliated with or endorsed by Jam.
