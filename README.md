<p align="center">
  <img src="assets/banner.svg" alt="template" width="100%" />
</p>

<p align="center">
  <strong>The starting point of a Forgeron repository.</strong><br />
  <sub>A Copier template: answer a few questions, get a repository with its CI, its hooks, its protections and a working skeleton.</sub>
</p>

<p align="center">
  <a href="https://github.com/forgeronsh/template/actions/workflows/ci.yml"><img src="https://github.com/forgeronsh/template/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
  <a href="https://github.com/forgeronsh/template/releases"><img src="https://img.shields.io/github/v/release/forgeronsh/template?style=flat-square&labelColor=0a0a0a&color=2e2e2e&label=version" alt="Version" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/github/license/forgeronsh/template?style=flat-square&labelColor=0a0a0a&color=2e2e2e" alt="License" /></a>
</p>

## Start a project

**With Claude** (recommended): open a Claude Code session with this repository and say what you want to build, or run the skill `new-project`. It asks what the project is for, proposes a name, a description and the answers below, shows the plan, then renders the project, checks it, commits it and, if you ask, creates the GitHub repository and sets its protections.

**By hand**, with [Copier](https://copier.readthedocs.io) 9.19.1 or later:

```bash
uvx copier@9.19.1 copy --trust gh:forgeronsh/template my-project
```

`--trust` lets the template run its tasks: draw the banner, `bun install` or `cargo generate-lockfile`. Then, in the project:

```bash
git init -b main && ./scripts/setup && ./scripts/check
```

Once the repository is on GitHub, its owner runs `./scripts/github-settings` once: the description, squash merges only, `main` protected (`ci-ok` and `conventional` required), release tags protected, secret scanning, Dependabot alerts, private vulnerability reporting.

## The questions

| Question | Choices |
| --- | --- |
| `project_name`, `description`, `owner` | The repository's name (kebab-case, 24 characters at most), one short neutral sentence (80 characters at most, the GitHub description), its GitHub owner. |
| `preset` | `base`: any language, scripts to fill. `ts`: a TypeScript monorepo with Bun, moon, oxlint, oxfmt, vitest, knip, dependency-cruiser, as in Stackforge and Linear. `cloudflare`: the TypeScript preset with a Worker (Hono, Wrangler). `rust`: a Cargo workspace with a core library free of I/O and a command line, strict lints, nextest and cargo-deny. |
| `method` | `nanofactory` or `none`. Nanofactory is the Claude Code plugin `nanofactory@nanofactory`: the project gets a section of `AGENTS.md` naming the Linear workspace and team (`linear_workspace`, `linear_team`) and the plugin declared in `.claude/settings.json`; nothing of the method is copied, and `docs/` is not rendered: it is for user documentation only, which the project creates when it has some, while the product, the architecture and every record of the work are Linear documents (Nanofactory NF-45). Minifactory is listed and not available yet. |
| `license` | `Apache-2.0` or `MIT`. |
| `updates` | `renovate` (actions by digest, packages, pre-commit hooks, the versions of `.prototools` and of the workflows; minor and patch merged once `ci-ok` is green) or `dependabot`. |
| `release` | Releases by hand: the workflow `Release` checks `ci-ok` and the number, tags `main` and publishes the GitHub release with generated notes. No release pull request, no changelog file. |

Every project gets: the README with its banner, the community files, issue forms and pull request templates, the git hooks (pre-commit), proto, the CI (hooks, lint, test, build, secret scan of the history, dependency review with its register of allowed licences and exceptions in `.github/dependency-review-config.yml`, `ci-ok`), CodeQL, OpenSSF Scorecard, Harden-Runner on every job, and `.copier-answers.yml`.

## Update a project

A project keeps its answers in `.copier-answers.yml`. In the project, on a branch:

```bash
uvx copier@9.19.1 update --trust --defaults
```

brings the template's latest release, merged with the project's own changes; `--data updates=dependabot` changes an answer at the same time. The project's skill `template` does it and resolves the conflicts.

## Work on the template

| Path | What it holds |
| --- | --- |
| `copier.yml` | The questions, the computed values, the files each answer leaves out, the tasks. |
| `template/` | What Copier renders. A `.jinja` file is rendered, the others are copied. |
| `tests/cases/` | The test cases: one Copier answers file each; the answers left out take their defaults. |
| `.claude/skills/new-project/` | The skill that interviews and renders a new project. |
| `.github/workflows/ci.yml` | The hooks of this repository, then every case rendered, checked for template syntax left and for the Nanofactory answer, and run with its own setup action, hooks and `scripts/check`; then `ci-ok`. |

A change to `template/` is done when the cases it touches render and pass their own checks; the CI runs them all. To try one by hand (here `ts`), with proto, pre-commit, Bun and Rust installed, render the working tree into a fresh folder:

```bash
uvx copier@9.19.1 copy --trust --defaults --data-file tests/cases/ts.yml . /tmp/demo-ts
```

Then, in `/tmp/demo-ts`: `git init`, a first commit, `./scripts/setup`, `pre-commit run --all-files` and `./scripts/check`. A release of this repository is the version projects update to: run the workflow `Release` (`gh workflow run release.yml -f version=1.2.3`).

## License

Apache-2.0. See [LICENSE](LICENSE).
