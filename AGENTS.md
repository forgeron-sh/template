# template: instructions for agents

This repository is the Copier template of a Forgeron repository: `copier.yml` asks the questions,
`template/` is what gets rendered. `README.md` describes both.

- `template/` is the project as it will be: a `.jinja` file is rendered with the answers, any other file is copied as is. A file that only one answer needs is left out in `copier.yml` (`_exclude`).
- A version pinned in `template/` is pinned exactly and taken from a Forgeron repository that already uses it (Stackforge, Linear, Minifactory), not from memory.
- The Nanofactory files (`template/.nanofactory/`, `template/.claude/skills/nf-*`, `template/nanofactory.toml.jinja`) are a copy of the layer in `forgeron-sh/nanofactory`: update them from there, never by hand.
- Before a commit: `pre-commit run --all-files`, and `python3 tests/render.py run --dirty <case>...` for every case the change touches (`python3 tests/render.py list`). It needs proto, pre-commit, Bun and Rust.
- Conventional Commits; release-please versions this repository from them, and its releases are the versions projects update to. No secret.
