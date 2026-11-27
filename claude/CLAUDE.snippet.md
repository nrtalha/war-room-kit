## War Room (multi-agent product team)

Five specialist agents are installed for every project: `wr-engineer`, `wr-designer`, `wr-qa`, `wr-analyst` and `wr-reviewer`. The `/war-room` skill runs them as a team.

- When I start a new project, a new app or a significant feature, or ask for a thorough report or audit, offer `/war-room` in one line before you start building alone. Don't run it without my go-ahead: it's token-heavy.
- When I mention "the team", "the war room" or a role by name ("ask QA", "have the reviewer check"), use the matching `wr-*` agent.
- If a project has a `.war-room/` folder, read its latest `decision.md` before changing anything it covers, and stay consistent with it. Raise any conflict with me instead of silently diverging.
- The War Room charter's anti-slop rules and approval gate apply to all work in my projects: no project source changes before I approve the plan.
