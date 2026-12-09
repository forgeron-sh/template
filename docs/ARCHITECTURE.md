# Architecture

## Overview

The parts of the repository and how they depend on each other.

## Layout

| Path | What it holds |
| --- | --- |
| `docs/` | The documentation. |
| `scripts/` | `check`, the one entry point of the checks; `banner.py`, the README banner. |
| `.github/` | CI, releases, issue forms and pull request templates. |
| `.pre-commit-config.yaml` | The git hooks, run locally and in CI. |

## Rules

The dependency rules between the parts, and how they are checked.
