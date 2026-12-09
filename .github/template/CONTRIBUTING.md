# Contributing to {{PROJECT_NAME}}

## Setup

Read `AGENTS.md` first: it is written for people as much as for agents. Then install the
toolchain the project names there.

## Making a change

1. Create a branch from `main` (`feat/<subject>`, `fix/<subject>`).
2. Make the change, with its tests.
3. Run `./scripts/check`: the CI runs the same script.
4. Commit with a Conventional Commit message (`feat(scope): subject`, `fix: subject`).
5. Open a pull request that says what changed, why, and how it was checked.

Pin exact versions and commit the lockfile. No dependency under GPL, AGPL or LGPL. Never
commit a secret: if you did, rotate it first. A vulnerability is reported as `SECURITY.md`
says, never in a public issue.
