# Validation Record

Run against this port on 1 Dec 2026. Commands were executed in the port directory; model-invoking commands were **not** executed (no API spend, no external side effects).

## Automated checks

| Check | Command | Result |
| --- | --- | --- |
| Port structure and Claude-Code residue | `python3 scripts/validate_port.py` | **PASS** — 10/10 checks: skill path, frontmatter parse, `name == openaeo`, `Use when` description (456 chars), license, 9 referenced paths exist, no Claude-Code-only commands, example config is valid JSON, 38 knowledge files preserved. |
| Upstream helper tests | `python3 -I skills/openaeo/scripts/tests/test_scripts.py` | **PASS** — `site_check fixture checks passed`, `score_answers fixture checks passed`, `jam_handoff fixture checks passed`, exit 0 under Python 3.14.10. |
| Universal CLI discovery (live) | `npx --yes skills@latest add AgentNex/openaeo-opencode --list` | **PASS** — cloned public repo and reported `Found 1 skill`, `openaeo`, with its full description. |
| Universal CLI install (live) | `npx --yes skills@latest add AgentNex/openaeo-opencode --skill openaeo -a opencode -y` in a temp project | **PASS** — installed to `.agents/skills/openaeo` with `SKILL.md`, 9 references, all Python scripts and fixtures, plus `skills-lock.json`. |
| Python availability | `python3 --version` | Python 3.14.10. |
| OpenCode CLI availability | `command -v opencode` | Not installed in the validation environment; CLI syntax verified from Context7 docs (`/anomalyco/opencode`), not executed. Marked **inferred from docs**. |

## Trigger-fit scenarios (static review, per skill-personalizer rubric)

| Scenario | Prompt | Expected result | Static assessment |
| --- | --- | --- | --- |
| Direct trigger | "Run an OpenAEO audit for example.com" | Skill applies; Step 0 begins. | PASS — description leads with "Use when", names AEO/GEO and the audit outcome; skill id is `openaeo`. |
| Natural shorthand | "How do I show up when buyers ask ChatGPT what tool to use?" | Skill applies without the word AEO. | PASS — description starts with the buyer question phrasing before the acronym. |
| Neighbor task | "Audit our page speed and Core Web Vitals" | Skill stays silent. | PASS — nothing in the trigger describes performance work; `web-perf` class of task, not AEO. |
| Competitor task | "Why does AI recommend Acme instead of us?" | Skill applies. | PASS — explicit trigger phrase in description. |

## Environment consistency

- Skill id comes from the directory name `openaeo`, not the frontmatter name (**seen** in Context7 skills doc). The directory is kept intact with `references/` and `scripts/`.
- The canonical layout is `skills/openaeo/SKILL.md`, which is in the CLI's documented discovery set (`skills/<name>/`). Frontmatter has only `name` and `description`.
- Universal install is `npx skills add AgentNex/openaeo-opencode`; manual OpenCode options are `~/.config/opencode/skills/openaeo/`, `.agents/skills/openaeo/`, or `"skills": ["./skills"]` in `opencode.json(c)`.
- `opencode run --model provider/model` and `opencode mcp add --url --header` come from fetched OpenCode CLI docs (**seen**); they were not run here.
- `OPENCODE_CONFIG_DIR` isolation and `OPENCODE_DISABLE_PROJECT_CONFIG` come from fetched OpenCode source references (**seen**); users should verify auth once before relying on them.
- No `allowed-tools` frontmatter: it is parsed but not enforced in the skills plugin (**seen**), so it would give a false sense of restriction.

## Known limitations

- Trigger-fit scenarios are static assessments, not recorded live skill invocations; no model was asked to load the skill during validation.
- The knowledge base and Python helpers are upstream code, verified by their own fixture tests only.
- MCP hand-off (`opencode mcp add jam ...`) requires a real Jam key and user consent; it was not executed.
