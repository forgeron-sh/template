<p align="center">
  <img src="assets/banner.svg" alt="template" width="100%" />
</p>

<p align="center">
  <strong>The starting point of a Forgeron repository.</strong><br />
  <sub>README, community files, CI, release-ready layout and the Nanofactory method, whatever the language.</sub>
</p>

<p align="center">
  <a href="docs/README.md">Docs</a> ·
  <a href="docs/ARCHITECTURE.md">Architecture</a> ·
  <a href="https://github.com/forgeron-sh/template/generate">Use this template</a>
</p>

## Start a project

1. **Use this template** (or `gh repo create <owner>/<name> --template forgeron-sh/template --private`), and give the repository a description: it becomes the bold line of the README.
2. The `Init` workflow runs on the first push. It fills `README.md`, `CONTRIBUTING.md`, `SECURITY.md`, `SUPPORT.md`, `AGENTS.md`, `CHANGELOG.md`, `CODEOWNERS` and the issue form config from `.github/template/`, draws the banner from the repository's name, and commits.
3. Then, by hand: run `./scripts/setup`, allow GitHub Actions to create pull requests (Settings, Actions, General) for release-please, delete `.github/workflows/init.yml` (the workflow token may not touch workflow files), pin the project's tools in `.prototools`, add the project's checks to `scripts/check`, turn on private vulnerability reporting, and fill `nanofactory.toml` with the skill `nf-setup`.

## What is inside

| Path | What it holds |
| --- | --- |
| `.github/template/` | The files the `Init` workflow fills with the name, description and owner. |
| `.github/workflows/` | `ci.yml` runs the hooks and `./scripts/check`; `release-please.yml` the releases; `pr-title.yml` checks that the title is a Conventional Commit; `init.yml` initialises a new copy once. |
| `.github/` | Issue forms (bug, feature, documentation, question), a pull request template per kind of change (`PULL_REQUEST_TEMPLATE/`), Dependabot for the actions. |
| `.github/actions/setup/` | Installs proto and the tools of `.prototools`, with a cache: every job that needs the toolchain calls it. |
| `.github/workflows/secrets.yml` | Secret scanning of the whole history (gitleaks, binary pinned by version and checksum). |
| `.prototools` | The exact versions of the project's tools (node, bun, go, python, moon…), installed by proto locally and in CI. |
| `scripts/setup` | Prepares a clone: `proto install`, then `pre-commit install`. |
| `.gitleaks.toml` | The rules of the secret scan, and where its false positives are declared. |
| `.claude/` | A Claude Code session hook that runs `scripts/setup` in cloud sessions, and the Nanofactory skills. |
| `.pre-commit-config.yaml` | Git hooks: file hygiene, secrets (gitleaks), `.editorconfig`, spelling (typos), Markdown, workflows (actionlint), Conventional Commits, `./scripts/check` before a push. |
| `release-please-config.json` | Releases from Conventional Commits: version, changelog, tag, GitHub release. |
| `assets/` | The banner, drawn by `scripts/banner.py <name>` (Python, standard library only). |
| `docs/` | Skeletons of the white paper and the architecture. |
| `scripts/check` | The one entry point of the checks, for the CI and for you. |
| `.nanofactory/`, `.claude/skills/nf-*`, `nanofactory.toml` | The Nanofactory method, a copy of layer 0.4.0 (`forgeron-sh/nanofactory`): the work lives in Linear. |
| `LICENSE`, `CODE_OF_CONDUCT.md` | Apache-2.0 and the code of conduct. |

The banner of a project is redrawn any time with `python3 scripts/banner.py <name>`.

## License

Apache-2.0. See [LICENSE](LICENSE).
