---
name: new-project
description: Create a new Forgeron repository from this template. Interviews the owner about what they want to build (a goal said in their own words, even dictated), proposes the name, description, preset, method, licence and options, then renders the project with Copier, checks it, commits it and, on request, creates the GitHub repository and sets its protections. Use when the owner wants to start, create, scaffold or initialise a project or repository.
---

# New project

You turn what the owner wants to build into the answers of `copier.yml`, render the project, and hand it over checked. Copier does the rendering; you never write the project's files by hand, so that every project made with the same answers is the same.

## 1. Understand the goal

Ask what the project is for, in their words: what it does, for whom, what it must run on, what it should not do. Accept a long, spoken, untidy answer. Ask at most two follow-up questions, only for what changes an answer below (does it run on Cloudflare? is there Rust? will it be published?).

## 2. Propose the answers

Read `copier.yml` for the current questions and choices; do not rely on this list being complete. Propose, each with one line of reason:

- `project_name`: kebab-case, a word or two (24 characters at most), available as a repository name.
- `description`: one short, neutral, general sentence that says what the project is (80 characters at most). It is the GitHub description and the bold line of the README: no tagline, no colon or second clause, no quotes, no list of features. "Run the tasks of any repository with one command", not "The single entry point to a repository's tasks: X orchestrates…". Copier refuses a description that breaks these rules.
- `owner`: `forgeronsh` unless told otherwise.
- `preset`:
  - `cloudflare` for anything served on the web or as an API on Cloudflare (Workers, D1, KV, R2);
  - `ts` for TypeScript libraries, tools or several packages that do not run on Cloudflare;
  - `rust` for a binary, a library or a performance-critical engine in Rust;
  - `base` for another language, or when the stack is not decided.

  A project that needs both Rust and TypeScript: say that no preset combines them yet, propose the preset of the main part, and record the gap for the owner.
- `method`: `nanofactory` by default (the work lives in Linear: tickets, deliveries, decisions, through the Claude Code plugin); then `linear_workspace` (`forgeronsh` unless told otherwise) and `linear_team`, the team's key (propose two to four capitals from the name; `nf-setup` creates the team if it does not exist); `none` for a small tool or an experiment. Minifactory is not available yet: say so if asked.
- `license`: `Apache-2.0` by default, `MIT` if asked. `updates`: `renovate` by default. `release`: yes, unless nothing will ever be published.

Show the proposal as a short table, with the folder (or repository) the project will be created in, and ask the owner to confirm or change it. Use the question tool when there is one, one question per open choice. Do not render before the owner confirms.

## 3. Render

From this repository's root, with Copier 9.19.1 or later (`uvx copier@9.19.1`, or `copier`):

```bash
uvx copier@9.19.1 copy --trust --defaults \
  --data project_name=<name> --data description="<sentence>" --data owner=<owner> \
  --data preset=<preset> --data method=<method> --data license=<licence> \
  --data updates=<updates> --data release=<true|false> \
  --data linear_workspace=<workspace> --data linear_team=<KEY> \
  gh:forgeronsh/template <folder>
```

- Render from `gh:forgeronsh/template`, which takes the latest release, so that `copier update` works later. Use the local checkout (`.`) only to try an unreleased change, and say so: such a project records a local path and must be pointed back at the repository before it can update.
- `--trust` runs the template's tasks: the banner, `bun install` for the TypeScript presets, `cargo generate-lockfile` for Rust. They need Python 3, and Bun or Rust for those presets.
- The folder must not exist, or be an empty clone of the new repository.

## 4. Check and commit

In the project folder:

```bash
git init -b main          # skip in a clone
./scripts/setup           # proto, the packages, the git hooks
./scripts/check           # lint, test, build
```

If a step fails, it is the template's fault, not the project's: report it to the owner with the error, fix it in this repository on a branch (a `fix:` commit, with the case of `tests/cases/` rendered and checked as the template's `README.md` shows), and render again. Do not patch the generated project by hand.

Then write the owner's goal into the project: the `## About` paragraph of `README.md` and the opening of `docs/white-paper.md` (with `method = nanofactory`, the `Identity` section of the team's Linear document `Product` instead: such a project has no `docs/`), from what they said in step 1, in their terms. Commit everything on `main` as `chore: initialise <name> from forgeronsh/template`.

## 5. Publish, only if asked

Creating a repository and pushing are outward actions: do them only when the owner asked for them in this conversation.

- Create the repository (private unless told otherwise), add the remote, push `main`. Do not copy the description from `.copier-answers.yml` by hand (YAML may quote or fold it): `./scripts/github-settings` sets it from the answer.
- The owner runs `./scripts/github-settings` once, as an admin: the description, the protections of `main` and of the release tags, squash merges, secret scanning, Dependabot alerts. A cloud session usually cannot write repository settings: give the owner the command instead.
- With `method = nanofactory`: install the plugin once (`claude plugin marketplace add forgeronsh/nanofactory`, then `claude plugin install nanofactory@nanofactory`), then the skill `nf-setup` creates in Linear what the team lacks.
- With `updates = renovate`: the Renovate GitHub app must be installed on the repository (or the organisation).

## 6. Report

Tell the owner, briefly: the answers used, where the project is, that `./scripts/check` passed (or what failed), what was committed and pushed, and what is left for them (settings, Renovate, `nf-setup`).
