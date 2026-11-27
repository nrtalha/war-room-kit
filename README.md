# War Room: a five-agent product team for Claude Code

Five specialist agents research a brief on their own, argue it out with evidence, agree a decision you approve, then build, test and review the result. They're installed once and available in every project.

| Agent | Role | Model |
|---|---|---|
| `wr-engineer` | Staff engineer: architecture, code, scaling, security | opus |
| `wr-designer` | Product designer: flows, visual system, states, a11y, copy | opus |
| `wr-qa` | QA lead: risk register, edge-case matrix, tests, verification | sonnet |
| `wr-analyst` | Product/business analyst: market, monetization, metrics, misuse, privacy | opus |
| `wr-reviewer` | Technical director: moderates the debate, writes the decision, final gate | opus |

`/war-room` is the skill that runs them as a team.

## How a session runs
```
Intake ─► Independent proposals ─► Cross-examination (≤2 rounds) ─► Decision (ADR)
                                                                        │
                                                             YOU APPROVE (hard gate)
                                                                        ▼
                       Review verdict ◄─ Verify (QA/Design/Analytics) ◄─ Build (by file ownership)
```
- **Independent first.** Each agent proposes without seeing the others, so the team doesn't anchor on the first idea.
- **The debate is structured.** Every critique has a steelman, a severity, evidence and an alternative (see `skills/war-room/references/debate-protocol.md`).
- **Nothing touches your source code before you approve `decision.md`.**
- **Everything gets written down** in `.war-room/<date>-<slug>/` inside the project: brief, proposals, debate, decision, QA matrix, analytics plan, build log, QA report and review.

## Install

Requirements: Claude Code (a recent version) and Python 3.8+.

```bash
# 1. Unzip, then from the kit folder:
python3 install.py --dry-run        # preview every change
python3 install.py                  # install for ALL projects (~/.claude)

# Optional: let agents message each other directly (experimental agent teams)
python3 install.py --enable-teams
```
On Windows, use `py install.py`. The kit installs to `%USERPROFILE%\.claude`, or to `CLAUDE_CONFIG_DIR` if you've set it.

**What the installer changes:**
- adds `agents/wr-*.md` and `skills/war-room/` under `~/.claude/`
- appends a marked block to `~/.claude/CLAUDE.md`, which makes every project aware of the team. Your existing content is kept, and the file is backed up first.
- with `--enable-teams` only: merges `"env": {"CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS": "1"}` into `~/.claude/settings.json`, after a backup
- writes a manifest, `~/.claude/.war-room-kit.json`, so uninstall removes exactly what it added

**Per-repo install** (commit it so collaborators get the team too):
```bash
python3 install.py --project /path/to/repo
```
Project agents take precedence over user-level ones with the same name, so you can tune a copy for one repo.

**Update:** re-run `install.py`. Changed files are backed up as `*.bak-<timestamp>`.
**Remove:** `python3 install.py --uninstall` (add `--project PATH` for a repo install).

## Use
Restart Claude Code, open any project, then:

```
/war-room build A sale tracker app for retail staff: offline-first, Android first
/war-room audit                       # review the current repo, prioritized roadmap
/war-room report Shopify Plus vs custom headless for a mid-market pet retailer
/war-room build ./docs/SOW.pdf        # a brief can be a file
```
You can also call any one agent directly, e.g. *"Use wr-qa to build an edge-case matrix for the checkout flow"* or *"Have wr-reviewer audit this PR."*

### Subagents or agent teams?
| | Without `--enable-teams` | With `--enable-teams` |
|---|---|---|
| Debate | The orchestrator relays each round | Teammates message each other directly |
| Cost | Lower | Higher (each teammate is a full session) |
| Works in | Any session, including `-p` / SDK | Interactive sessions only |
| Status | Stable | Experimental (resume doesn't restore teammates) |

The skill detects which one is available and says which it's using. One side effect of agent teams: while the flag is on, Claude Code may start *any* named subagent as a teammate, even outside `/war-room`. Turn it off with `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=0` if that gets in your way.

## Tuning
- **Cost:** change `model:` in each agent file (`opus`, `sonnet`, `haiku` or `inherit`). For small tasks, ask for two or three agents instead of the full room.
- **Your taste:** agents have `memory: user`, so they keep durable lessons in `~/.claude/agent-memory/<agent>/` across projects. Tell them what you liked or rejected and it carries over.
- **Standards:** edit `skills/war-room/references/charter.md`. Every agent reads it first.
- **Permissions:** to cut down on prompts, pre-approve your usual commands (e.g. `Bash(npm run test:*)`) in `settings.json`.

## Layout
```
claude/
  agents/            wr-engineer, wr-designer, wr-qa, wr-analyst, wr-reviewer
  skills/war-room/
    SKILL.md         the orchestrator (/war-room)
    references/      charter.md · debate-protocol.md · templates.md
  CLAUDE.snippet.md  the block appended to CLAUDE.md
install.py
```
