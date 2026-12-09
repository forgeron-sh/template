# Architecture

## Overview

The parts of the repository and how they depend on each other.

## Layout

| Path | What it holds |
| --- | --- |
| `docs/` | The documentation. |
| `scripts/` | `setup` prepares a clone; `lint`, `test` and `build` are the steps of the CI; `check` runs them all; `banner.py` draws the README banner. |
| `.prototools` | The pinned versions of the tools, installed by proto. |
| `.github/` | CI, releases, issue forms and pull request templates. |
| `.pre-commit-config.yaml` | The git hooks, run locally and in CI. |

## Rules

The dependency rules between the parts, and how they are checked.
