# template: instructions for agents

This repository is the template of a Forgeron repository. A copy becomes a project when the
`Init` workflow fills `.github/template/` and moves it into place: `README.md` describes the
flow.

- Edit the project files in `.github/template/`; the root `README.md` describes the template itself.
- The Nanofactory files (`.nanofactory/`, `.claude/skills/nf-*`, `nanofactory.toml`) are a copy of
  the layer in `forgeron-sh/nanofactory`: update them from there, never by hand.
- Run `./scripts/check` before every commit. Conventional Commits. No secret.
