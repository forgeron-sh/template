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
3. Then, by hand: run `./scripts/setup`, allow GitHub Actions to create pull requests (Settings, Actions, General) for release-please, require the checks `ci-ok` and `conventional` on `main` (a ruleset), delete `.github/workflows/init.yml` (the workflow token may not touch workflow files), pin the project's tools in `.prototools`, fill `scripts/lint`, `scripts/test` and `scripts/build`, turn on private vulnerability reporting, and fill `nanofactory.toml` with the skill `nf-setup`.

## What is inside

| Path | What it holds |
| --- | --- |
| `.github/template/` | The files the `Init` workflow fills with the name, description and owner. |
| `.github/workflows/ci.yml` | In parallel: hooks, lint, test, build and the secret scan of the whole history, the dependency review of a pull request (vulnerabilities, GPL-family licences), then `ci-ok`, the one check to require. Harden-Runner in audit mode on every job of every workflow. Least privilege per job, actions pinned by SHA, no persisted credentials, documentation-only pull requests skip lint, test and build, a new push cancels the running checks, results in the job summary, test reports and `dist/` kept as artifacts. |
| `.github/workflows/` | `release-please.yml` the releases (with an attested publish job to uncomment), `pr-title.yml` the Conventional Commit title, `init.yml` the initialisation of a new copy, `codeql.yml` the static analysis (the workflows; a project adds its languages), `scorecard.yml` the OpenSSF Scorecard grade and badge. Dependency review, CodeQL and Scorecard need a public repository, or GitHub Advanced Security for the first two. |
| `.github/actions/run/` | Runs `scripts/<name>` with its output folded, its result and duration in the job summary, the end of its output there on failure. |
| `.github/scripts/junit-summary.py` | Turns the JUnit reports of `reports/` into the job summary and annotations on the failing lines. |
| `.github/zizmor.yml` | The security audit of the workflows (zizmor, a pre-commit hook). |
| `.github/` | Issue forms (bug, feature, documentation, question), a pull request template per kind of change (`PULL_REQUEST_TEMPLATE/`), Dependabot for the actions. |
| `.github/actions/setup/` | Installs proto and the tools of `.prototools`, with a cache: every job that needs the toolchain calls it. |
| `.prototools` | The exact versions of the project's tools (node, bun, go, python, moon…), installed by proto locally and in CI. |
| `scripts/setup` | Prepares a clone: `proto install`, then `pre-commit install`. |
| `.gitleaks.toml` | The rules of the secret scan, and where its false positives are declared. |
| `.claude/` | A Claude Code session hook that runs `scripts/setup` in cloud sessions, and the Nanofactory skills. |
| `.pre-commit-config.yaml` | Git hooks: file hygiene, secrets (gitleaks), `.editorconfig`, spelling (typos), Markdown, workflows (actionlint, zizmor), Conventional Commits, `./scripts/check` before a push. |
| `release-please-config.json` | Releases from Conventional Commits: version, changelog, tag, GitHub release. |
| `assets/` | The banner, drawn by `scripts/banner.py <name>` (Python, standard library only). |
| `docs/` | Skeletons of the white paper and the architecture. |
| `scripts/lint`, `scripts/test`, `scripts/build` | The project's steps, one script each: the CI runs them in parallel jobs, `scripts/check` one after the other. Tests write JUnit reports to `reports/`, the build its output to `dist/`. |
| `scripts/check` | Everything the CI checks, in one command (and the pre-push hook). |
| `.nanofactory/`, `.claude/skills/nf-*`, `nanofactory.toml` | The Nanofactory method, a copy of layer 0.4.0 (`forgeron-sh/nanofactory`): the work lives in Linear. |
| `LICENSE`, `CODE_OF_CONDUCT.md` | Apache-2.0 and the code of conduct. |

The banner of a project is redrawn any time with `python3 scripts/banner.py <name>`.

## License

Apache-2.0. See [LICENSE](LICENSE).
