#!/usr/bin/env python3
"""Render the template's cases with Copier and check what comes out.

    python3 tests/render.py list                  # the cases, one per line (CI's matrix)
    python3 tests/render.py render <case> <dst>   # render one case into <dst>, a fresh git repository
    python3 tests/render.py verify <dst>          # static checks of a rendered project
    python3 tests/render.py run [<case>...]       # render, verify, pre-commit and scripts/check

`run` needs the tools of each case on the machine (proto, pre-commit, Bun, Rust); CI runs
`render` and `verify`, then the rendered project's own setup action, hooks and check.
Copier renders the committed template (HEAD) unless --dirty is given.
"""
import argparse
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
COPIER = os.environ.get("COPIER", "copier")

# Each case is a set of answers; the rest are the defaults of copier.yml.
CASES = {
    "base": {"preset": "base"},
    "base-minimal": {"preset": "base", "method": "none", "license": "MIT",
                     "updates": "dependabot", "release": "false"},
    "ts": {"preset": "ts"},
    "cloudflare": {"preset": "cloudflare", "updates": "dependabot"},
    "rust": {"preset": "rust", "method": "none"},
}

# A file that must exist in every project, and the files of each preset.
COMMON = [".copier-answers.yml", "README.md", "AGENTS.md", "CLAUDE.md", "LICENSE", "SECURITY.md",
          "assets/banner.svg", "assets/banner.png", ".github/workflows/ci.yml",
          ".github/workflows/codeql.yml", ".pre-commit-config.yaml", "scripts/github-settings"]
PRESET_FILES = {
    "base": [],
    "ts": ["package.json", "bun.lock", ".moon/workspace.yml", "packages/core/src/index.ts"],
    "cloudflare": ["package.json", "bun.lock", ".moon/workspace.yml", "packages/core/src/index.ts",
                   "apps/worker/wrangler.jsonc", "apps/worker/src/app.ts"],
    "rust": ["Cargo.toml", "Cargo.lock", "rust-toolchain.toml", "crates/core/src/lib.rs", "crates/cli/src/main.rs"],
}
# Files of a preset that must not leak into another one.
FOREIGN = {"package.json", "Cargo.toml", "apps", "packages", "crates", ".moon"}
# Template syntax left in a rendered file; GitHub's `${{ }}` is not one.
LEFTOVER = re.compile(r"(?<!\$)\{\{|\{%|%\}")
SKIP_DIRS = {".git", "node_modules", "target", "assets"}


def sh(*cmd, cwd=None, env=None):
    print("+", " ".join(str(c) for c in cmd), flush=True)
    subprocess.run([str(c) for c in cmd], cwd=cwd, env=env, check=True)


def render(case, dst, dirty=False):
    answers = dict(CASES[case], project_name=f"demo-{case}")
    dst = pathlib.Path(dst)
    if dst.exists():
        shutil.rmtree(dst)
    cmd = [COPIER, "copy", "--trust", "--defaults", "--quiet"]
    if not dirty:
        cmd += ["--vcs-ref", "HEAD"]
    for key, value in answers.items():
        cmd += ["--data", f"{key}={value}"]
    sh(*cmd, ROOT, dst)
    sh("git", "init", "--quiet", "--initial-branch", "main", cwd=dst)
    sh("git", "add", "--all", cwd=dst)
    # moon and a few hooks need a commit; the hooks run later, on every file.
    sh("git", "-c", "user.name=template", "-c", "user.email=template@example.invalid",
       "commit", "--quiet", "--no-verify", "-m", "chore: render the template", cwd=dst)


def verify(dst):
    dst = pathlib.Path(dst)
    answers = (dst / ".copier-answers.yml").read_text(encoding="utf-8")
    preset = re.search(r"^preset: (\S+)$", answers, re.M).group(1)
    errors = []
    for rel in COMMON + PRESET_FILES[preset]:
        if not (dst / rel).exists():
            errors.append(f"missing: {rel}")
    expected = {pathlib.PurePath(p).parts[0] for p in PRESET_FILES[preset]}
    for name in FOREIGN - expected:
        if (dst / name).exists():
            errors.append(f"foreign to the preset {preset}: {name}")
    for path in sorted(dst.rglob("*")):
        rel = path.relative_to(dst)
        if any(part in SKIP_DIRS for part in rel.parts) or not path.is_file():
            continue
        if path.suffix == ".jinja":
            errors.append(f"unrendered: {rel}")
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for number, line in enumerate(text.splitlines(), 1):
            if LEFTOVER.search(line):
                errors.append(f"template syntax left: {rel}:{number}: {line.strip()}")
    method = re.search(r"^method: (\S+)$", answers, re.M).group(1)
    settings = json.loads((dst / ".claude" / "settings.json").read_text(encoding="utf-8"))
    agents = (dst / "AGENTS.md").read_text(encoding="utf-8")
    plugin = "nanofactory@nanofactory" in settings.get("enabledPlugins", {})
    section = "## Work method: Nanofactory" in agents and "- Linear: workspace `" in agents
    if (method == "nanofactory") != plugin or (method == "nanofactory") != section:
        errors.append(f"method {method}: plugin declared {plugin}, AGENTS.md section {section}")
    for copy in (".nanofactory", "nanofactory.toml", ".claude/skills/nf-run"):
        if (dst / copy).exists():
            errors.append(f"copy of the Nanofactory method: {copy}")
    for script in (dst / "scripts").iterdir():
        if script.suffix != ".py" and not os.access(script, os.X_OK):
            errors.append(f"not executable: scripts/{script.name}")
    for error in errors:
        print(f"::error title=verify {dst.name}::{error}")
    if errors:
        sys.exit(1)
    print(f"verify {dst.name}: ok")


def run(cases, dirty):
    with tempfile.TemporaryDirectory(prefix="template-") as tmp:
        for case in cases:
            dst = pathlib.Path(tmp) / case
            render(case, dst, dirty)
            verify(dst)
            sh("./scripts/setup", cwd=dst)
            env = dict(os.environ, SKIP="no-commit-to-branch")
            sh("pre-commit", "run", "--all-files", "--show-diff-on-failure", cwd=dst, env=env)
            sh("./scripts/check", cwd=dst)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    r = sub.add_parser("render")
    r.add_argument("case", choices=CASES)
    r.add_argument("dst")
    r.add_argument("--dirty", action="store_true", help="render the working tree, not HEAD")
    v = sub.add_parser("verify")
    v.add_argument("dst")
    a = sub.add_parser("run")
    a.add_argument("cases", nargs="*", help="cases to run (default: all)")
    a.add_argument("--dirty", action="store_true", help="render the working tree, not HEAD")
    args = ap.parse_args()
    if args.command == "list":
        print("\n".join(CASES))
    elif args.command == "render":
        render(args.case, args.dst, args.dirty)
    elif args.command == "verify":
        verify(args.dst)
    else:
        unknown = sorted(set(args.cases) - set(CASES))
        if unknown:
            ap.error(f"unknown cases: {', '.join(unknown)}")
        run(args.cases or list(CASES), args.dirty)


if __name__ == "__main__":
    main()
