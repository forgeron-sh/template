# {{PROJECT_NAME}}: instructions for agents

{{DESCRIPTION}}

Run `./scripts/check` before every commit: the CI runs the same script, and the git hooks
(`pre-commit install`) run it before a push.

- Everything is in English: code, comments, documentation.
- Commit messages and pull request titles are Conventional Commits: release-please versions from them.
- Never commit a secret. Pin exact versions and commit the lockfile.
- No GPL, AGPL or LGPL dependency.
- `CLAUDE.md` is one line, `@AGENTS.md`: edit this file, not that one.

## Where things are

- `docs/` the white paper, the architecture and the rest of the documentation.
- `.prototools` the pinned versions of the tools (proto); `scripts/setup` installs them and the git hooks.
- `scripts/lint`, `scripts/test`, `scripts/build` the steps of the CI; `scripts/check` runs them all; `scripts/banner.py` redraws `assets/banner.svg` and `assets/banner.png`.

## Work method: Nanofactory

The work of this repository lives in Linear (workspace and team in `nanofactory.toml`) with the Nanofactory method: read `.nanofactory/METHOD.md` and `.nanofactory/protocol.md` before a mission.

- Linear is the record: every event of a mission is written there before you go on, with the comment prefixes of `.nanofactory/protocol.md`, and read back. If Linear cannot be written, stop.
- Decisions are issues of kind `Decision`; they are the authority when `Done` (accepted). Do not build on one `In Review`. Only the owner moves a decision.
- A ticket says what to do and how to check it; a mission is the brief that gives one or more ready tickets to an agent, with a budget and a scope. The next mission is in the team's project `In Progress`: the first issue of kind `Mission` in `Todo` whose *blocked by* are all `Done`.
- One agent at a time runs a mission (skill `nf-run`), over one or more sessions. The first claims it by pushing its branch; a branch that exists means the mission is taken; a later session resumes from the last `[handover]`. Past its `budget`, it stops with `Problem`.
- Progress of the mission is written on the mission, what concerns one ticket on that ticket; the report is on the mission. A mission writes only its own records, the code, and the tickets it creates. Deliverables are documents in the drive of the ticket, the mission or the project (`.nanofactory/METHOD.md` section 2, Drives). A finding becomes a ticket in `Triage`, *related to* the mission.
- A second, fresh agent reviews only when the mission carries a `review:` label (`.nanofactory/review.md`).
- A choice between real options is a decision (`nf-decide`); if it needs measuring, a bench first (`nf-bench`).
- Stop and ask only in the cases of `.nanofactory/METHOD.md` section 6.
- Several missions at once: skill `nf-orchestrate`. An orchestrator merges alone only `afk` missions without review, with green CI and within their scope; the owner merges the rest.
- Before pushing: the repository's check and `python3 .nanofactory/check.py`. Before handing back a mission: `nf-audit` on it prints nothing.
