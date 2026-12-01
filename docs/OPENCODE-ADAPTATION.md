# Skill Audit and OpenCode Adaptation Map

**Scope:** `wespreadjam/openaeo` @ `c2ceed6` (main, 1 Dec 2026) → this repository.
**Evidence:** full recursive GitHub tree via the Context MCP server; raw `SKILL.md`, plugin manifests and README; a local clone of all 61 files; OpenCode documentation fetched through Context7 (`/anomalyco/opencode`, `/malhashemi/opencode-skills`). Claims are marked **seen** (found in a file or fetched doc) or **inferred** (reasoned from that evidence).

## 1. What upstream actually is (reverse-engineered)

**Seen — inventory:** 61 tracked files. `.claude-plugin/{plugin.json,marketplace.json}` are a Claude Code plugin marketplace manifest (`plugin.json`: name `openaeo`, version `1.2.1`, author Jam, MIT). `skills/openaeo/SKILL.md` is a 13-step procedure with YAML frontmatter (`name`, `description`, `license`). `skills/openaeo/references/` has 9 on-demand documents. `skills/openaeo/scripts/` has 3 stdlib Python helpers plus a fixture-based test suite. `knowledge/` has method, playbooks and case studies, written to work without the skill.

**Seen — architecture:** progressive disclosure is already correct. `SKILL.md` holds the workflow; long data (`jam-data.md`, `scoring.md`, `site-checks.md`) and executable code live in `references/` and `scripts/`. Skills are retrieved by description, so the trigger surface is the frontmatter `description`.

**Seen — token economics:** `SKILL.md` is ~15.8 KB; references and knowledge are loaded only when a step says to read them. No change needed beyond a slightly clearer description.

## 2. Findings

| # | Severity | Finding (evidence) | Action |
| --- | --- | --- | --- |
| 1 | P0 | Install instructions are Claude Code–only: `/plugin marketplace add`, `/plugin install`, `/openaeo:openaeo`, `claude plugin ...` (**seen**, README.md lines 29–42). | Rewritten to OpenCode discovery paths, `skills` array, natural-language invocation. |
| 2 | P0 | Automatic answer collection assumes `claude -p` and warns about `CLAUDE.md`/memory inherited by subagents (**seen**, SKILL.md Step 2). | Replaced with `opencode run --model provider/model` from an empty temp dir, optional `OPENCODE_CONFIG_DIR` isolation, and model-agnostic engine labels. |
| 3 | P0 | Jam MCP connection uses `claude mcp add --transport http` (**seen**, references/jam.md line 93). | Replaced with `opencode mcp add --url --header` plus an `opencode.json` MCP stanza using `{env:JAM_API_KEY}`. |
| 4 | P1 | Devtools reference says "Claude in a fresh subagent" and treats Claude as the only automatic agent (**seen**, references/devtools.md lines 7, 14, 21, 40–41). | Generalized to the configured OpenCode model via clean `opencode run`; other engines collected by the user. |
| 5 | P1 | Description says "asks Claude automatically" (**seen**, SKILL.md frontmatter and intro). | Description now starts with `Use when` and leads with buyer questions, AI search visibility, AEO/GEO and competitor recommendations; body names the actual provider/model. |
| 6 | P1 | Plugin manifests have no meaning in OpenCode v2 (**seen**, `.claude-plugin/*`; **inferred** from OpenCode skill docs). | Removed from the port; authorship preserved in LICENSE and README. |
| 7 | P2 | "Claude" appears as an engine name in Jam's historical data (**seen**, jam-data.md, jam.md). | Preserved: those are measured audit facts, not agent assumptions. |
| 8 | P2 | Generic agent wording in knowledge base (**seen**, knowledge/method/README.md, devtool-playbook.md). | Preserved verbatim; it is already model-neutral. |

## 3. Mapping: upstream → OpenCode

| Upstream behavior | OpenCode behavior | Why (evidence) | Verify |
| --- | --- | --- | --- |
| Plugin marketplace install | Canonical portable skill at `skills/openaeo/`, installed with `npx skills add AgentNex/openaeo-opencode` into any supported agent; manual OpenCode paths remain available | The skills CLI discovers `skills/<name>/SKILL.md` and installs to each agent's directory; OpenCode also accepts `skills` array in `opencode.json` (**seen**, vercel-labs/skills docs via Context MCP + Context7) | `npx skills add AgentNex/openaeo-opencode --list`; `python3 scripts/validate_port.py` |
| `/openaeo:openaeo` slash command | Ask "run an OpenAEO audit for …"; skill loads by description | OpenCode has a native `skill` tool; no plugin slash command in this port (**inferred** from docs) | Direct-trigger prompt test in docs/VALIDATION.md |
| `claude -p` in a temp dir | `cd "$(mktemp -d)" && opencode run --model <provider/model> "..."` | `opencode run` is the documented non-interactive mode and accepts `--model` (**seen**, docs/cli/commands.mdx) | Dry-run the command with `--help`; no model invocation during validation |
| Inherit-CLAUDE.md contamination warning | Empty cwd + optional `OPENCODE_CONFIG_DIR="$(mktemp -d)"` | That env var replaces the global config dir; `OPENCODE_DISABLE_PROJECT_CONFIG=1` skips project instructions (**seen**, config.ts and server-process.ts via Context7) | Report must name provider/model, not "claude.ai" |
| Fresh subagent | Fresh `opencode run` from an empty folder | Child sessions inherit parent instructions; a separate run is cleaner (**seen** in upstream rationale, applied to OpenCode) | Step 7 reference uses only `opencode run` |
| `claude mcp add` | `opencode mcp add jam --url ... --header ...` or `mcp.servers.jam` in config (**seen**, docs/mcp-servers.mdx) | OpenCode remote MCP schema uses `type: remote`, `url`, `headers` with `{env:NAME}` | `opencode.json.example` parses as JSON |
| Frontmatter `name/description/license` | Same three fields plus `metadata` (port, upstream, version) | `allowed-tools` is parsed but not enforced in the skills plugin; avoided (**seen**, plugin schema) | Validator checks fields and `name == directory` |
| Python stdlib scripts | Copied unchanged | Already portable; no vendor coupling (**seen**, script imports) | Upstream test suite passes |

## 4. Deliberate non-changes

- Audit method, scoring rules, report structure, templates, case studies and playbooks are byte-for-byte upstream. They are vendor-neutral and evidence-backed.
- Jam's single labeled ad at the end of the report and its factual source attributions stay, per upstream's rules.
- `aeo/` output layout stays compatible, so reruns and upstream fixtures still work.

## 5. Universal packaging pass (skill-generalizer)

**Seen** from the universal skills CLI docs (`vercel-labs/skills` via Context MCP and Context7): discovery scans `skills/<name>/SKILL.md`, `.agents/skills/`, and many agent-specific containers — but **not** `.opencode/skills/`. Frontmatter must carry `name` and `description`; publication guidance warns to keep it minimal for cross-agent compatibility.

Changes made for public release:

- Moved the canonical skill from `.opencode/skills/openaeo/` to `skills/openaeo/` so `npx skills add AgentNex/openaeo-opencode` finds it directly. There is now one source of truth, not two copies.
- Reduced frontmatter to `name` and `description`; license and port metadata moved to README/LICENSE.
- Generalized the body from "OpenCode port" to "any coding agent that loads SKILL.md", with OpenCode as one worked example (install paths, `opencode run`, MCP config).
- README leads with the one-line install command and documents agent selection flags.
- Validator now checks the canonical path and the minimal-frontmatter rule.

## 6. Recommendation labels

- `openaeo` skill: **personalize** — valuable method, needed local environment and trigger changes.
- `knowledge/` set: **keep** — already portable.
- `.claude-plugin/`: **remove** — no consumer in OpenCode.
