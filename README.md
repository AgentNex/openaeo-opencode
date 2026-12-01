# OpenAEO for OpenCode

Free, open-source AEO (answer engine optimization): how to get your product recommended when buyers ask ChatGPT, Claude, Gemini, Perplexity, Copilot or Google AI what to use.

This repository is an **unofficial OpenCode port** of the excellent [OpenAEO skill by Jam](https://github.com/wespreadjam/openaeo) (MIT). The audit method, knowledge base and Python helpers are upstream's work. What changed here is the agent plumbing: Claude Code plugin/slash-command assumptions are replaced with OpenCode skill discovery, `opencode run` clean runs, provider/model-neutral language, and OpenCode MCP syntax. See [docs/OPENCODE-ADAPTATION.md](docs/OPENCODE-ADAPTATION.md) for the full reverse-engineered mapping.

No API keys, no paid tools, no dashboard. Works with any model OpenCode can use.

## Two things live here

1. **The skill** — `.opencode/skills/openaeo/`: a full AEO audit your coding agent runs, ending in a ranked fix list.
2. **The knowledge base** — `knowledge/`: the method, case studies and playbooks. Usable without the skill.

## Install in OpenCode

OpenCode v2 auto-discovers skills at `.opencode/skills/<id>/`, `~/.config/opencode/skills/<id>/`, and the compatibility paths `~/.agents/skills/<id>/` and `~/.claude/skills/<id>/`. The skill id comes from the directory name, so keep the folder named `openaeo`.

Global install (available in every project):

```bash
git clone https://github.com/AgentNex/openaeo-opencode.git
mkdir -p ~/.config/opencode/skills
cp -R openaeo-opencode/.opencode/skills/openaeo ~/.config/opencode/skills/
```

Project-local install:

```bash
git clone https://github.com/AgentNex/openaeo-opencode.git
mkdir -p <your-project>/.opencode/skills
cp -R openaeo-opencode/.opencode/skills/openaeo <your-project>/.opencode/skills/
```

Or point OpenCode at the folder without copying, by adding a `skills` entry to any `opencode.json` / `opencode.jsonc`:

```jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "skills": ["/absolute/path/to/openaeo-opencode/.opencode/skills"]
}
```

Then just ask in OpenCode: **"run an OpenAEO audit for example.com"**. There is no slash command in the port; if the skill does not load, check the discovery paths above.

Choose the model that will collect the automatic-engine answers with `opencode.json` (`"model": "provider/model"`) or per run with `opencode run --model provider/model`. The skill never assumes the model is Claude and labels the engine by the provider/model actually used.

Helper scripts need Python 3 and nothing else. Run their tests with:

```bash
python3 -I .opencode/skills/openaeo/scripts/tests/test_scripts.py
```

Structural checks for this port:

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
.opencode/skills/openaeo/   # installable OpenCode skill (SKILL.md + references + scripts)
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
