# template: instructions for agents

This repository is the Copier template of a Forgeron repository: `copier.yml` asks the questions,
`template/` is what gets rendered. `README.md` describes both.

- `template/` is the project as it will be: a `.jinja` file is rendered with the answers, any other file is copied as is. A file that only one answer needs is left out in `copier.yml` (`_exclude`).
- A version pinned in `template/` is pinned exactly and taken from a Forgeron repository that already uses it (Stackforge, Linear, Minifactory), not from memory.
- Nanofactory is not copied: with `method = nanofactory` the project gets the section of `AGENTS.md` that `forgeronsh/nanofactory` gives in `plugin/reference/setup.md`, Where things are (before 0.22.0, `METHOD.md` section 2), and the plugin declared in `template/.claude/settings.json.jinja`. When that section changes there, change `template/AGENTS.md.jinja` the same way.
- Before a commit: `pre-commit run --all-files`, and every case of `tests/cases/` the change touches rendered and checked as `README.md` (Work on the template) shows. No test script: a case is a Copier answers file, and the CI calls Copier and the project's own checks directly.
- Conventional Commits. A release is made by hand with the workflow `Release`, and its releases are the versions projects update to. No secret.

## Work method: Nanofactory

The work of this repository lives in Linear with the Nanofactory method, from the Claude Code plugin `nanofactory@nanofactory` (`forgeronsh/nanofactory`).

- Linear: workspace `forgeronsh`, team `TPL`.
- Use the plugin's skills: `nf-run` to work a ticket, `nf-next`, `nf-plan`, `nf-decide`, `nf-bench`, `nf-review`, `nf-orchestrate`, `nf-audit`, `nf-setup`, `nf-migrate`. Without the plugin, read `plugin/reference/METHOD.md` of `forgeronsh/nanofactory` before any work.
